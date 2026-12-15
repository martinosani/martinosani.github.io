---
title: "One byte before the quote: unauthenticated RCE in MailEnable's SMTP inbound scripting"
description: "MailEnable escapes quotes in bytes, then lets the server's locale decide what a character is: on a Japanese code page, one lead byte in MAIL FROM turns the sender address into VBScript that runs as SYSTEM."
tags: [vulnerability-research, mailenable, rce, windows, vbscript]
---

* TOC
{:toc}

## Introduction

Escaping is a promise about what a string will look like when someone else reads it. MailEnable's SMTP connector makes that promise in bytes, then hands the string to a reader that sees characters.

On most servers the two views agree. On a server whose thread ANSI code page is Japanese (CP932) and that has SMTP inbound scripting turned on, they don't, and the gap is wide enough for unauthenticated remote code execution. A client puts one byte in front of a quote in `MAIL FROM`, and the rest of the sender address stops being data: it becomes VBScript, which the connector compiles and runs as `NT AUTHORITY\SYSTEM`. `MAIL FROM` comes before authentication, so the attacker needs no account, only a connection to the SMTP port. The other double-byte code pages (Chinese, Korean) should behave the same way, but I only tested Japanese.

The bug needs two things:

1. MailEnable's SMTP inbound scripting must be enabled. It is a documented, supported feature, and it is off by default.
2. The connector's thread ANSI code page must be double-byte. That isn't a MailEnable setting; it comes from the Windows locale of the SYSTEM account. I expect it to be double-byte by default on Japanese, Chinese and Korean Windows installs, but my own test machine was an en-US install that I switched to Japanese by hand.

The Potentially Affected Systems section covers both conditions.

I notified the vendor on 7 November 2026. The fix shipped in **MailEnable Standard 10.63**, released 3 December 2026; its [release notes](https://www.mailenable.com/Standard-ReleaseNotes.txt) list an unauthenticated RCE in SMTP inbound scripting as fixed and credit my report. If you run MailEnable with SMTP inbound scripting enabled, upgrade to 10.63.

| | |
|---|---|
| Product | MailEnable Standard 10.62 (fixed in 10.63) |
| Component | `MESMTPC.EXE`, SMTP connector (service `MESMTPCS`, runs as LocalSystem) |
| Bug | `"` → `""` escaping is done on bytes, then defeated by `MultiByteToWideChar(CP_THREAD_ACP, 0)` |
| Code | MAIL hook builder `FUN_1401248b0` (escape and substitution); `FUN_1400ca530` → `FUN_1400c9db0` (conversion) |
| CVE | Requested, not yet assigned |
| CWE | CWE-94 (code injection), CWE-116 (improper encoding or escaping of output) |
| Attacker | Unauthenticated, with network access to SMTP (TCP 25/587) |
| Impact | VBScript runs in-process as `NT AUTHORITY\SYSTEM` |

Everything below was analyzed and tested on MailEnable 10.62. This post does not analyze the 10.63 fix. The binary:

| | |
|---|---|
| Product | MailEnable Standard Edition 10.62 |
| Binary | `MESMTPC.EXE` (SMTP connector, service `MESMTPCS`, runs as LocalSystem) |
| SHA-256 | `7692A3981CD89586756CFEB3D53509FB8956893ADB50FDAA35F22DC147441CFC` |
| MD5 | `F3D4F9F5D4CAEB9084CFE08937EFC8C2` |
| File version | 1.0.0.59 (FileDescription: MailEnable SMTP Connector) |

Every address below is from that file at image base `0x140000000`. The C listings are Ghidra pseudocode from it, trimmed for reading: `...` marks lines I cut and the comments are mine. In the MAIL hook listing and the `FUN_1400ca530` and `FUN_1400c9db0` listings I also renamed the variables (and, in the MAIL hook, wrote the `std::string` calls in C++ form); each listing's header maps the new names back to Ghidra's. The one-line `FUN_1400c9da0` listing has no variables to rename.

## Vulnerability Discovery

I had already written this one off. The escaping looked correct, so I closed the lead and moved on. What brought me back was a question I should have asked the first time: escaped in which encoding?

### A line in a list of input sources

I started by mapping the SMTP connector before looking for bugs in it. I worked through `MESMTPC.EXE` statically, building up the listener, the per-connection object, the command dispatcher, the full verb set, and every place client data enters the process. That inventory ended up with 17 input sources and 9 trust boundaries.

One entry in that list was a single line: a VBScript hook, `Config\Scripts\SMTP-Inbound.VBS`, with client data spliced into the script text. My lab install didn't have it configured, so it wasn't live. When I wrote the threat model for the connector, it went into the bucket for config-gated paths: high impact if it works, but only after a documented configuration change.

The next day I went back to it.

### What the vendor says about it

First question: is this a real feature, or dead code? The main manuals didn't help. The *MailEnable Standard Guide* and the *MailEnable API Guide* don't cover it; the "scripting" they talk about is PowerShell. The only documentation I found was a ReadMe inside a sample pack, `SMTPSCR_35.zip` ("MailEnable SMTP Inbound Scripting", for MailEnable 3.5 and later).

That zip also ships a sample `SMTP-Inbound.VBS`, the same file name the binary builds a path to. It's a sample for administrators to copy, not part of a default install. The ReadMe describes two gates: (1) the script has to be at `Config\Scripts\SMTP-Inbound.VBS`, and (2) a per-verb registry switch (`MAIL`, `RCPT`, `DATA Script Status`) has to be `1`. Neither is in place by default, and the switches are read only when the connector restarts.

The sample itself was the interesting part. It puts the client-controlled tokens inside double-quoted VBScript string literals. Here is its `ME_MAIL` function, the one the MAIL hook calls, unedited apart from the first comment line, which is mine:

```vb
' SMTP-Inbound.VBS from SMTPSCR_35.zip (MailEnable SMTP Inbound Scripting sample), ME_MAIL only
Function ME_MAIL()
  sIPAddress="%IPADDRESS%"
  sPostoffice="%POSTOFFICE%"
  sSender="%SENDER%"
  sCurrentResponse="%RESPONSE%"

  '
  ' Perform your stuff here using the variables above
  '
  ME_ResultData = "250 My Response: %SENDER% OK" & Chr(13) & Chr(10)
  ME_MAIL=ME_Success
End Function
```

`ME_RCPT` and `ME_DATA` assign the same tokens, plus `%RECIPIENTS%` (and, in `ME_RCPT`, `%RECIPIENT%`). In this function alone `%SENDER%` appears twice: once assigned to a variable, and once inside the reply string the script sends back.

Those tokens are not variables. `MESMTPC` fills them in by textual find/replace on the script source, and only then hands the result to the VBScript engine. The value the client typed after `MAIL FROM:` becomes part of the program text. The script author never receives it as a runtime value, so nothing written in VBScript can defend against it. Whether the feature is safe depends entirely on what the connector does to the value before the substitution, and that is where I looked next.

### The escape that worked

The substitution routine is `FUN_140151590` (RVA `0x151590`). My hypothesis was simple: it doesn't validate client input, so a remote client can inject VBScript.

Decompiled, `FUN_140151590` turns out to be a plain find-and-replace on a `std::string`. It takes four arguments that matter here:

1. the string to edit (the routine writes the result back into it rather than returning a new string)
2. the text to search for
3. the text to put in its place
4. a maximum number of replacements

All the calls below pass `0xffffffff` (-1) as the maximum, which means no limit, so every occurrence is replaced. After each replacement the search resumes just past the inserted text, so the routine never rescans what it has just put in; that's why doubling quotes doesn't loop forever. Everything happens on raw `char` bytes: it matches the search bytes and copies the replacement bytes in exactly as they are, with no notion of characters, encodings or VBScript syntax, and no filtering of its own. On its own, then, the routine doesn't protect anything.

The connector uses this one routine for two different jobs. With a token such as `%SENDER%` as the search text, it pastes a client value into the script source. With `"` as the search text and `""` as the replacement, it escapes a client value before that paste.

So the escaping, if there is any, has to be in the callers. Each hooked verb has a builder that assembles the script source. This is the MAIL hook, `FUN_1401248b0` (RVA `0x1248b0`). `script` holds the text of `SMTP-Inbound.VBS`, `value` is a scratch copy of one client value, and `conn` is the per-connection object:

```c
// FUN_1401248b0, MAIL hook builder ("ME_MAIL"), MESMTPC.EXE 10.62, base 0x140000000
// Renamed from Ghidra: conn = param_1, script = local_2e0, value = local_2b0,
// reply = param_3, reply_line = local_178, result = local_188.
// param_4 and param_5 are the builder's own arguments, passed through to the host unchanged.
// FUN_140151590 = find-and-replace, FUN_140152080 = copy the first line of a string.
    FUN_140151590(script,"%IPADDRESS%",conn->client_ip,0xffffffff);      // conn+0x1b68, inserted raw
    FUN_140151590(script,"%POSTOFFICE%",conn->postoffice,0xffffffff);    // conn+0x1c88, inserted raw
    value = conn->mail_from;                                             // conn+0xb2ac, the sender, stored as [SMTP:<address>]
    FUN_140151590(value,QUOTE,TWO_QUOTES,0xffffffff);                    // escape:  "  ->  ""  (bytes)
    FUN_140151590(script,"%SENDER%",value.c_str(),0xffffffff);           // substitute the escaped value
    value = conn->helo;                                                  // conn+0xce0c, client HELO/EHLO value
    FUN_140151590(value,QUOTE,TWO_QUOTES,0xffffffff);                    // same escape
    FUN_140151590(script,"%HELO%",value.c_str(),0xffffffff);
    ...                                                                  // %SENDERAUTH%, %NDR%: constants
    FUN_140152080(reply,CR,1,reply_line);                                // first line of the connector's reply
    FUN_140151590(script,"%RESPONSE%",reply_line,0xffffffff);            // inserted raw
    result = FUN_1400c8f60(script.c_str(),"ME_MAIL",param_4,param_5);    // hand the ANSI script source to the VBScript host

// Constants:  QUOTE      = "    (0x14021c8ec; 0x14021c910 in the HELO pair)
//             TWO_QUOTES = ""   (0x14021c8dc; 0x14021c90c in the HELO pair)
//             CR         = "\r" (0x14021c964)
```

Before a free-text client value goes into the script, the builder runs the same find/replace on it with `"` → `""`. The RCPT and DATA builders escape `%SENDER%` and `%HELO%` the same way, and also `%RECIPIENT%` and `%RECIPIENTS%` (RCPT) or `%RECIPIENTS%` (DATA). Inside a VBScript string literal, `""` is a literal quote character, so a client value can't close the literal any more.

That's the correct escape for the context the sample uses. I tried to break it anyway:

- **Other entries to the engine?** The script host, `FUN_1400c8f60` (RVA `0xc8f60`), has four call sites: the three escaping verb builders, and `FUN_1400c9500`. That fourth one has no direct callers and just passes its arguments through, so it adds no unescaped path.
- **Tokens inserted raw?** `%IPADDRESS%` is numeric Winsock text, `%POSTOFFICE%` is a configured postoffice name, and two other tokens are constants. That leaves `%RESPONSE%`, which is the first line of the reply the connector composed for the verb. I traced every reply on the script path: each one is a canned constant, or echoes only the numeric client IP or a count. The sender address never appears in any of them.
- **Second-order nesting?** Planting a later token's name inside an earlier value just substitutes another escaped or quote-free value. No lone quote comes out.

So I wrote it down as closed. My note said the quote breakout was blocked on 10.62. What it left open was minor: a bare line feed in a client value could break the script's compilation (a denial-of-service or logic question, not injection), and admin scripts that don't follow the sample might use a token unsafely. It recommended moving on to other leads.

### Right, but in which encoding?

My "closed" verdict had only tested the escape against a plain ASCII quote, and it had stopped at the builder. One question was still unasked: can the `"` → `""` escape be bypassed by an encoding or an odd byte pattern? Answering it meant following the script text the rest of the way into the engine.

**The host.** The builder hands the assembled ANSI source to the VBScript host, `FUN_1400c8f60`. The host creates a script-site object (a `CScriptSiteBasic` wrapped in ATL's `CComObject`, named by its vtable symbol), passes it the string `"vbscript"`, and then hands it the script source by calling the method in slot `+0x88` of the object's vtable. That slot holds `FUN_1400ca530` (RVA `0xca530`), and that method is where the source meets the engine.

`FUN_1400ca530` is a thin wrapper around the standard Windows Script interface call `IActiveScriptParse::ParseScriptText`, which gives the engine a block of source code to parse. It asks the engine for its parse interface, and fails with `E_NOINTERFACE` if there isn't one. ParseScriptText only accepts UTF-16 text, so the wrapper first converts the ANSI source to UTF-16, and only then makes the call. Here it is, trimmed:

```c
// FUN_1400ca530, CScriptSiteBasic: parse script text, MESMTPC.EXE 10.62, base 0x140000000
// Renamed from Ghidra: site = param_1, source = param_2, item_name = param_3, engine = uVar9,
// parser = local_80, code_page = local_6c, length = local_88, wide_buf = puVar12 + lVar1 + 0x50,
// converted = local_28, wide_source = local_30, wide_item = local_38, parse_if = local_20,
// excepinfo = local_c8, result = local_5c. Early returns replace Ghidra's if/else nesting.
// FUN_1400c9da0 = pick the code page, FUN_1400c9db0 = ANSI -> UTF-16 conversion.
    if (*(char *)(site + 0x20) == '\0') return 0x80004005;         // E_FAIL
    engine = FUN_1400d0f20(site + 0x10);                            // the script engine
    FUN_1400caaf0(parser,engine);                                   // ask the engine for its parse interface
    if (FUN_1400ca920(parser) != '\0') return 0x80004002;           // E_NOINTERFACE (parser released first)
    code_page = FUN_1400c9da0();                                    // code page to convert with
    ...                                                             // item_name is NULL from the host: wide_item = L""
    length = lstrlenA(source) + 1;                                  // ANSI script source in bytes, terminator included
    ...
    // wide_buf: stack buffer of length * 2 bytes (one UTF-16 unit per input byte), rounded up to 16
    converted = FUN_1400c9db0(wide_buf,source,length,code_page);    // ANSI -> UTF-16
    wide_source = converted;
    parse_if = FUN_1400d0f20(parser);
    result = parse_if->vtable[0x28 / 8](parse_if,wide_source,wide_item,
                                        0,0,0,0,2,0,&excepinfo);    // ParseScriptText, flags 2 = SCRIPTTEXT_ISVISIBLE
    ...
    return result;
```

After the interface pointer, the nine arguments in the last call line up with ParseScriptText's signature: the code, the item name, then a context object, delimiter, source cookie and starting line (all zero), the flags, no result variant, and an exception-info buffer. If `FUN_1400ca530` returns an error, which is what a script that doesn't compile produces, the host writes `Script Syntax Error: HRESULT = %ld.` into its output buffer, which ends up as the SMTP reply.

**The code page.** Which code page? `FUN_1400c9da0` (RVA `0xc9da0`) answers in one line:

```c
undefined8 FUN_1400c9da0(void)

{
  return 3;                                         // 3 == CP_THREAD_ACP
}
```

`CP_THREAD_ACP` is the ANSI code page of the calling thread, so the result depends on the server's locale rather than on anything MailEnable configures.

**The conversion.** `FUN_1400c9db0` (RVA `0xc9db0`) does the conversion with flags set to zero:

```c
// FUN_1400c9db0, ANSI -> UTF-16 conversion, MESMTPC.EXE 10.62, base 0x140000000
// Renamed from Ghidra: wide_buf = param_1, source = param_2, wide_len = param_3,
// code_page = param_4, written = iVar1.
LPWSTR FUN_1400c9db0(LPWSTR wide_buf,LPCSTR source,int wide_len,UINT code_page)

{
  int written;
  
  if ((wide_buf == (LPWSTR)0x0) || (source == (LPCSTR)0x0)) {
    wide_buf = (LPWSTR)0x0;
  }
  else {
    *wide_buf = L'\0';
    written = MultiByteToWideChar(code_page,0,source,-1,wide_buf,wide_len);   // code_page = 3 (CP_THREAD_ACP), flags = 0
    if (written == 0) {                                                       // conversion failed:
      wide_buf = (LPWSTR)0x0;                                                 // return NULL
    }
  }
  return wide_buf;                                  // the converted UTF-16 text
}
```

The flags argument is `0`, so `MB_ERR_INVALID_CHARS` is not set. (I didn't test whether setting it would make Windows refuse the byte sequences used below.)

Put the pieces in order and the problem is visible before any payload exists:

```
client sends MAIL FROM:<...>                    the address arrives as raw bytes
    |
    v
FUN_1401248b0   MAIL hook builder
    |   FUN_140151590(value,QUOTE,TWO_QUOTES)   escape: every " byte (0x22) becomes "" (0x22 0x22)
    |   FUN_140151590(script,"%SENDER%",value)  paste the escaped value into the script text
    v
FUN_1400c8f60   script host                     receives the finished script as ANSI bytes
    |
    v
FUN_1400ca530   script-site parse wrapper
    |   FUN_1400c9da0()                         returns 3 (CP_THREAD_ACP): use the thread's ANSI code
    |                                           page, which comes from the server's locale
    |   FUN_1400c9db0()                         MultiByteToWideChar(CP_THREAD_ACP, 0) groups the
    |                                           bytes into characters, using that code page
    |   - - - - - - - - - - - - - - - - - - - - above this line: bytes / below it: characters
    v
IActiveScriptParse::ParseScriptText             the VBScript parser decides, character by character,
                                                where each string literal starts and ends
```

The escape runs on bytes. The decision about where one character ends and the next begins is made afterward, by the server's locale. That ordering is the whole bug.

On a double-byte code page (CP932 Japanese, CP936 Simplified Chinese, CP949 Korean, CP950 Traditional Chinese), some byte values are lead bytes: they announce that the next byte belongs to the same character. If a lead byte sits right before the escaped `""`, the decoder might take the lead byte and the *first* quote as one character, and leave the second quote standing alone. A lone quote closes the literal. This is the same family as the old GBK `addslashes` SQL injection bypass, with VBScript on the other end.

The reading rested on an assumption I couldn't settle statically. `0x22` is not a normal trail byte in these code pages, so Windows might just as well emit two characters and keep both quotes. I needed to ask Windows directly.

### Asking Windows

On the system I used for this research, I wrote a small PowerShell probe that calls `MultiByteToWideChar(cp, 0, ...)` through P/Invoke. It feeds the function `[lead, 0x22, 0x22]`, which is what the escape produces from an input of `<lead>"`, and counts how many `U+0022` characters come out the other side.

My first version was wrong. It took the output as a `char[]`, and in the CP1252 sanity case a `0x22` input byte came back as `0x0000`, which can't be right, so I threw those results away. The fixed version receives the output into a plain byte buffer and assembles each UTF-16 code unit by hand. Here it is with comments added and the variable names spelled out; the logic and the output format are the same as in the script I ran, which is saved with my test notes:

```powershell
# MultiByteToWideChar probe: does a DBCS lead byte swallow one of the escaped quotes?
#
# MESMTPC escapes " as "" on raw bytes, then converts the whole script with
# MultiByteToWideChar(CP_THREAD_ACP, 0, ...). This probe calls the same Windows API,
# with the same flags (0), on a few short byte sequences and counts how many
# double quotes (U+0022) come out of the conversion.
#
# How to run it:
#   1. Save this script as mbtwc_probe.ps1 on any Windows machine. MailEnable is not
#      needed, and neither is a Japanese locale: the code page (932 or 1252) is passed
#      to the API explicitly, so an en-US system works.
#   2. From a command prompt or a PowerShell window, in the folder holding the file:
#        powershell -NoProfile -ExecutionPolicy Bypass -File .\mbtwc_probe.ps1
#      No administrator rights are needed. -ExecutionPolicy Bypass applies only to this
#      run. Starting a new powershell process each time also avoids an Add-Type
#      "type already exists" error if you run the script twice in the same session.
#   3. It prints 12 lines, one per test case.

# Declare MultiByteToWideChar from kernel32.dll so PowerShell can call it (P/Invoke).
# The output buffer is a plain byte[]: every UTF-16 code unit lands in it as two
# bytes, low byte first, and the script decodes them by hand.
$signature = @'
[DllImport("kernel32.dll", SetLastError=true)]
public static extern int MultiByteToWideChar(
    uint   CodePage,         // code page to decode with, e.g. 932 or 1252
    uint   dwFlags,          // 0 here, as in MESMTPC (no MB_ERR_INVALID_CHARS)
    byte[] lpMultiByteStr,   // input bytes
    int    cbMultiByte,      // number of input bytes
    [System.Runtime.InteropServices.Out] byte[] lpWideCharStr,   // output buffer
    int    cchWideChar);     // output buffer size, in UTF-16 code units
'@
$Win32 = Add-Type -MemberDefinition $signature -Name MBK3 -Namespace W3 -PassThru

# Convert $InputBytes with code page $CodePage and print one result line:
#   cp=<code page> in=[input bytes] n=<UTF-16 units produced> out=[those units] quotes=<count of U+0022>
function Test-Seq($CodePage, $InputBytes) {
    # Room for 32 UTF-16 code units (2 bytes each); the inputs below are only 2 or 3 bytes.
    $outputBytes = New-Object byte[] 64

    # The conversion itself, with flags = 0 as in MESMTPC.
    # Returns how many UTF-16 code units it wrote.
    $unitCount = $Win32::MultiByteToWideChar($CodePage, 0, $InputBytes, $InputBytes.Length, $outputBytes, 32)

    # The input bytes as hex, e.g. "81,22,22".
    $inputHex = ($InputBytes | ForEach-Object { $_.ToString('X2') }) -join ','

    # Rebuild each UTF-16 code unit from its two bytes (low byte first) and keep it as hex, e.g. "30FB".
    $units = @()
    for ($i = 0; $i -lt $unitCount; $i++) {
        $low  = [int]$outputBytes[$i * 2]
        $high = [int]$outputBytes[$i * 2 + 1]
        $units += ($low + ($high -shl 8)).ToString('X4')
    }

    # Count the double quotes (U+0022) that survived the conversion.
    $quotes = 0
    foreach ($unit in $units) { if ($unit -eq '0022') { $quotes++ } }

    Write-Output ('cp=' + $CodePage + ' in=[' + $inputHex + '] n=' + $unitCount + ' out=[' + ($units -join ' ') + '] quotes=' + $quotes)
}

# Controls: an ordinary 'A' (0x41) followed by an escaped quote ("" = 0x22 0x22).
Test-Seq 1252 ([byte[]](0x41, 0x22, 0x22))   # single-byte code page: both quotes should survive
Test-Seq 932  ([byte[]](0x41, 0x22, 0x22))   # CP932, but 0x41 is not a lead byte: both should survive

# The real test: a CP932 lead byte right before the escaped quote. This is what
# the escape makes of a client value <lead>". The six lead bytes are spread across
# CP932's two lead-byte ranges, 0x81-0x9F and 0xE0-0xFC.
foreach ($lead in 0x81, 0x87, 0x8f, 0x9f, 0xe0, 0xfc) { Test-Seq 932 ([byte[]]($lead, 0x22, 0x22)) }

# For comparison: a lead byte followed by a single quote, with no escaping applied.
foreach ($lead in 0x81, 0x87, 0xe0, 0xfc) { Test-Seq 932 ([byte[]]($lead, 0x22)) }
```

Its output, unedited:

```
cp=1252 in=[41,22,22] n=3 out=[0041 0022 0022] quotes=2
cp=932 in=[41,22,22] n=3 out=[0041 0022 0022] quotes=2
cp=932 in=[81,22,22] n=2 out=[30FB 0022] quotes=1
cp=932 in=[87,22,22] n=2 out=[30FB 0022] quotes=1
cp=932 in=[8F,22,22] n=2 out=[30FB 0022] quotes=1
cp=932 in=[9F,22,22] n=2 out=[30FB 0022] quotes=1
cp=932 in=[E0,22,22] n=2 out=[30FB 0022] quotes=1
cp=932 in=[FC,22,22] n=2 out=[30FB 0022] quotes=1
cp=932 in=[81,22] n=1 out=[30FB] quotes=0
cp=932 in=[87,22] n=1 out=[30FB] quotes=0
cp=932 in=[E0,22] n=1 out=[30FB] quotes=0
cp=932 in=[FC,22] n=1 out=[30FB] quotes=0
```

The first two lines are the controls: on CP1252, and on CP932 with an ordinary `A`, both quotes come through. The next six are the real test. Under CP932 with flags `0`, each lead byte I tried, from `0x81` to `0xFC`, folds itself and the first quote into a single `U+30FB` (the katakana middle dot, `・`), and the second quote survives. The last four lines feed a lead byte and a single quote: the pair becomes one `U+30FB` and no quote is left.

In terms of the script:

```
attacker sends          81 22
after the escape        81 22 22          <- quote doubled, as designed
after conversion        [81 22]  [22]     <- lead byte swallows the FIRST quote
                         one      U+0022
                         wide
                         char
```

A single-byte code page has no lead bytes, so the doubled quote stays a pair and the escape holds. My earlier "closed" verdict was right, but only for single-byte locales.

### Into the live service

Three things were still unproven: a lead byte surviving the SMTP parser, MailEnable actually running with a double-byte thread code page, and the breakout happening inside the real service.

Reachability came first. On the unchanged CP1252 install, with scripting enabled and an instrumented script, I sent `MAIL FROM:<a\x81"b@c.com>` and the connector replied `250 Sender OK`. The script logged:

```
sSender = [SMTP:a<U+0081>"b@c.com]
```

Both the lead byte and the quote had passed `MAIL FROM` validation and reached `%SENDER%`, and on a single-byte code page the escaped quote stayed inert.

Then the locale, which was the first obstacle. `Set-WinSystemLocale ja-JP` changes `CP_ACP` to 932, but the connector asks for `CP_THREAD_ACP`, and for a LocalSystem service that follows the SYSTEM account's default user locale in `HKU\.DEFAULT`. I had to set that to ja-JP as well, and then reboot; restarting the service was not enough. After the reboot, a SYSTEM process converting with `CP_THREAD_ACP` turned `[81,22,22]` into `30FB 0022`, the same as the probe.

Then I sent the same `MAIL FROM` again. This time the reply was different:

```
Script Syntax Error: HRESULT = -2147352319.
```

That's `0x80020101`, and it's the message the script host `FUN_1400c8f60` writes when `FUN_1400ca530` returns an error. The string literal around `%SENDER%` now closes at `"[SMTP:a<U+30FB>"`, which leaves `b@c.com]"` as invalid code. In the live service, the escape was gone.

A syntax error means the parser is reading my bytes as code. What remained was to give it code that compiles.

## Exploitation

### Getting the payload past the validator

The payload travels inside the sender address of `MAIL FROM`, so the whole thing, breakout quote and injected code included, has to pass MailEnable's sender-address validation. The validator, `FUN_1401513E0` (RVA `0x1513e0`), rejects spaces, commas, colons and semicolons, any address without exactly one `@`, and a `'` anywhere after the `@`. The payload works around those restrictions:

- The string arguments (the ProgID and the command line) are built from `Chr()` calls, so they need no spaces, commas, colons or semicolons. The code around them, `CreateObject(`, `.Run(`, `&`, contains none of those characters either.
- The only literal double quote in the address is the single breakout quote, which the validator permits.
- A trailing VBScript comment character (`'`) absorbs whatever the connector and the script append after the injected code. The validator rejects a `'` after the `@`, so the comment has to come before it.
- A dummy `@domain` with one `@` and one dot keeps the address shaped like an address.

The crafted command, with `0x81` written as `\x81`:

```
MAIL FROM:<a\x81"&CreateObject(Chr(...)).Run(Chr(...))'@c.com>
```

The script I tested with contains the line `sSender = "%SENDER%"`. On a CP932 host, after the escape, the substitution and the conversion, that line reaches the parser as:

```vb
sSender = "[SMTP:a<U+30FB>"&CreateObject(Chr(...)).Run(Chr(...))'@c.com]"
```

With the `Chr()` calls evaluated, that's `CreateObject("WScript.Shell").Run("<cmd>")`, followed by a comment. The line is valid VBScript, so the rest of the script compiles and runs as usual.

### The exploit

`exploit.py` is a standalone Python script that builds this payload for a chosen command and sends it as the `MAIL FROM`. It's on GitHub, in my [vr repository][exploit-repo]. Run it only against servers you own or are authorized to test.

### Same bytes, two locales

I ran the identical 484-byte `MAIL FROM` against MailEnable 10.62, with scripting enabled, under two locales.

| Host code page | SMTP reply | What happened |
|---|---|---|
| CP932 (Japanese) | `250` | The injected code ran inside the connector and launched `cmd /c whoami`, which wrote `nt authority\system` to a marker file in `C:\poc` |
| CP1252 (Western) | `250` | Inert. The escaping holds, no command runs, no file is created |

The injected code runs in-process in a LocalSystem service, triggered by one `MAIL FROM` after the usual `HELO`, with no authentication and no valid recipient: the MAIL hook fires on `MAIL FROM`.

The reply is `250` on both hosts, and that reply comes from the script itself (the test script answers `MAIL` with `250 Sender OK`). A working payload leaves the script valid, because the comment absorbs the leftover text, so the script compiles, runs the injected call and answers as usual. Only a broken payload shows up in the SMTP session, as the syntax error above. The reply can't tell a successful injection from an inert one; the server's code page decides whether the injected code runs.

The binary under test was the stock, unmodified 10.62 `MESMTPC.EXE` identified above. There was no patching, debugger or hooking: the service itself executed the injected code.

### What's proven and what isn't

**Demonstrated end to end**

- Code execution as `NT AUTHORITY\SYSTEM` from one unauthenticated `MAIL FROM`, on MailEnable Standard 10.62 (x64 connector), Windows 10 Pro x64 build 10.0.19045 (22H2), installed as en-US and switched to Japanese (system locale and `HKU\.DEFAULT` set to ja-JP, CP932, then rebooted).
- The same input being inert on CP1252, with the same `250` reply.

**Expected from the code, not tested**

- The vendor's sample script as shipped. My test script uses the same `sSender = "%SENDER%"` pattern, but I didn't run the exploit against the unmodified sample, where `%SENDER%` appears in several places, including the reply string.
- A Windows install that is Japanese, Chinese or Korean from the start. I expect its SYSTEM locale to give a double-byte thread code page without any change, but my machine was switched by hand.
- CP936, CP949 and CP950. They use the same lead-byte mechanism, so I expect identical behavior, but I only ran CP932.
- The other tokens. `%HELO%` is escaped and substituted the same way in the MAIL builder shown above, and `%RECIPIENT%` / `%RECIPIENTS%` in the RCPT and DATA builders. The dynamic tests used `%SENDER%`.
- Whether `MB_ERR_INVALID_CHARS` would have stopped it.

## Potentially Affected Systems

A server is exposed when all of the following hold.

**It runs a vulnerable MailEnable version.** 10.62 is confirmed by dynamic exploitation, and 10.63 contains the fix. I expect earlier builds to be affected too: the scripting feature has existed since MailEnable 3.5, and I'd expect the same byte-level quote doubling and `CP_THREAD_ACP` conversion there. That's an assumption based on the feature's history, not a test result or a code comparison: I only analyzed 10.62. I also only tested the Standard edition and didn't check the Professional or Enterprise builds.

**SMTP inbound scripting is enabled. This is non-default.** The feature is enabled per verb under

```
HKLM\SOFTWARE\WOW6432Node\Mail Enable\Mail Enable\CONNECTORS\SMTP\Scripts
    "MAIL Script Status" (and/or RCPT / DATA Script Status) = DWORD 1
```

and `Config\Scripts\SMTP-Inbound.VBS` must use a client token inside a double-quoted string literal, which is the pattern of the scripting sample. A default MailEnable install doesn't meet this condition.

**The connector's thread code page is double-byte.** This comes from the Windows locale, not from MailEnable. `CP_THREAD_ACP` follows the SYSTEM account's default user locale (`HKEY_USERS\.DEFAULT`). A Western-default install (CP1252) is single-byte and not affected. On a Japanese, Chinese or Korean Windows install I expect it to be CP932, 936, 949 or 950 with no change, which would leave the scripting feature as the only non-default element; I haven't verified that on a natively localized install.

**The attacker can reach SMTP.** Network access to TCP 25 or 587 is all it takes. No authentication is needed. With the MAIL hook enabled, which is the configuration I tested, no valid recipient is needed either, because the hook fires on `MAIL FROM`. On a server with only the RCPT or DATA hook enabled, the script runs later in the SMTP session: the DATA hook needs an accepted recipient first, and I didn't test either of those configurations.

### What to do

Upgrade to MailEnable 10.63. If you can't upgrade yet, turn the SMTP inbound script hooks off, or remove every client-controlled token (`%SENDER%`, `%HELO%`, `%RECIPIENT%`, `%RECIPIENTS%`) from `SMTP-Inbound.VBS`.

Sanitizing inside the script won't work. The injection happens while `MESMTPC` assembles and compiles the script source, before any script statement runs, so a script can't clean up at runtime what has already been compiled into it. The connector exposes client values only through this textual `%TOKEN%` substitution; there's no bound-parameter or accessor API that would deliver them as data. `sSender="%SENDER%"` is a normal, correct use of the feature, so the fix had to be made in `MESMTPC`.

For anyone building something similar, the fix options from my report apply generally:

- Pass client values to the script as bound runtime parameters instead of substituting them into source.
- Escape after the conversion, on the UTF-16 text, so the escape and the parser agree on what a character is.
- Reject or strip DBCS lead bytes and control characters in substituted values.
- Call `MultiByteToWideChar` with `MB_ERR_INVALID_CHARS` and refuse malformed sequences (as noted above, I didn't test this one against the payload).

Whatever the design, escape in the encoding your parser reads.

## Disclosure Timeline

| Date | Event |
|---|---|
| 2026-11-07 | Vendor notification |
| 2026-12-03 | MailEnable 10.63 released with the fix, crediting the report |
| 2026-12-07 | [Advisory](/advisories/mailenable-smtp-inbound-scripting-rce/) published |

I've requested a CVE ID; none has been assigned yet. I'll update this post when one is.

[exploit-repo]: https://github.com/martinosani/vr/tree/master/security-advisories/mailenable/smtp-inbound-scripting-rce

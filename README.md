```text
█████    ██████    █████   ██  ██      ██    █████
██  ██       ██   ██       ██ ██      ███    ██  ██
██  ██       ██   ██       ████      ████    ██  ██
█████     █████    ████    ███      ██ ██    █████
██  ██       ██       ██   ████     ██████   ████
██  ██       ██       ██   ██ ██       ██    ██ ██
█████    ██████   █████    ██  ██      ██    ██  ██
    │  │             │        │     │        │     │
    ▒  ▒             ▒        ▒     ▒        ▒     ▒
    ░  ░             ░        ░     ░        ░     ░
```

**[Enter the live signal →](https://b3sk4rr.github.io/B3SK4RR/)**

```text
+--[ 01 / ABOUT ME ]-----------------------------------------+
|  B3SK4R  ::  security research / network infrastructure    |
|             agentic AI / building, breaking & learning     |
|                                                            |
|  I explore how systems work, where they bend, and how      |
|  to build useful tools around what I learn.                |
+------------------------------------------------------------+
```

### Current signal

```text
     .       *          .          *       .
  [ security ] ---- [ networks ] ---- [ agents ]
     *       .          *          .       *
```

<details>
<summary><strong>Security research</strong> · CTF, HTB, credential exposure</summary>

I work through security challenges, investigate exposed credentials, and document the path from an observation to a finding. Responsible disclosure and reverse engineering are part of that work when the evidence and publication status allow it.

```text
[ recon ]──>[ test ]──>[ evidence ]──>[ write-up ]
```

</details>

<details>
<summary><strong>Network infrastructure</strong> · radio, mesh, hardware</summary>

I experiment with network infrastructure, wardriving hardware, ESP32 mesh devices, enclosures, and the software that ties them together.

```text
   node A ─── node B
      ╲       ╱
       ─ gateway ─
```

</details>

<details>
<summary><strong>Agentic AI</strong> · orchestration, state, observability</summary>

I build and study agent orchestration: how multiple workers coordinate, how state survives a long-running task, and how to see what the system is actually doing.

```text
  input ──> orchestrator ──┬──> worker
                          ├──> worker
                          └──> review ──> result
```

</details>

### What I'm building

**[Mail Sender](https://github.com/B3SK4RR/mail-sender)** — a desktop app for sending individual plain-text emails. It supports CSV/XLSX recipient lists, recipient-specific text, multiple attachments, Gmail, and custom SMTP delivery.

```text
+--[ 02 / BUILD LOG ]----------------------------------------+
|  PROJECT  : mail-sender                                    |
|  INPUT    : CSV / XLSX  ->  recipient-specific text        |
|  OUTPUT   : Gmail / custom SMTP  +  attachments            |
|  STATUS   : building / breaking / learning                 |
+------------------------------------------------------------+
```

### The control room

```text
+--[ 03 / AGENT SHIFT ]--------------------------------------+
|                                                            |
|   [01] [02] [03] [04] [05]    ::    research / build       |
|                 \  |  /                                    |
|               [ B3SK4R ]  <---  [ CHIP BAG ]               |
|                 /  |  \                                    |
|   [06] [07] [08] [09] [10]    ::    test / ship / repeat   |
|                                                            |
|   10 agents on duty. Human operator on snack break.        |
+------------------------------------------------------------+
```

```text
  .      *          .          *      .
      [ signal / systems / experiments ]
  *          .          *          .
```

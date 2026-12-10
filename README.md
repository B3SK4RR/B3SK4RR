![Animated B3SK4R pixel-art banner with falling code and vertical bleed](assets/b3sk4r-banner.gif)

```text
╔═[ B3SK4R / SIGNAL FOUND ]════════════════════════════════════════════════╗
║  SECURITY RESEARCH  ::  NETWORK INFRASTRUCTURE  ::  AGENTIC AI           ║
║  building / breaking / learning                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
```

I explore the edges between offensive security, connected hardware, and systems that coordinate other systems. I like work I can take apart, test, rebuild, and explain.

### Explore the lab

<details>
<summary><strong>01 / Security research</strong> · CTF, HTB, credential exposure</summary>

I work through security challenges, investigate exposed credentials, and document the path from an observation to a finding. Responsible disclosure and reverse engineering are part of that work when the evidence and publication status allow it.

```text
[ recon ]──>[ test ]──>[ evidence ]──>[ write-up ]
```

</details>

<details>
<summary><strong>02 / Network infrastructure</strong> · radio, mesh, hardware</summary>

I experiment with network infrastructure, wardriving hardware, ESP32 mesh devices, enclosures, and the software that ties them together.

```text
   node A ─── node B
      ╲       ╱
       ─ gateway ─
```

</details>

<details>
<summary><strong>03 / Agentic AI</strong> · orchestration, state, observability</summary>

I build and study agent orchestration: how multiple workers coordinate, how state survives a long-running task, and how to see what the system is actually doing.

```text
  input ──> orchestrator ──┬──> worker
                          ├──> worker
                          └──> review ──> result
```

</details>

### Shipped

**[Mail Sender](https://github.com/B3SK4RR/mail-sender)** — a desktop app for sending individual plain-text emails. It supports CSV/XLSX recipient lists, recipient-specific text, multiple attachments, Gmail, and custom SMTP delivery.

```text
  .      *          .          *      .
      [ signal / systems / experiments ]
  *          .          *          .
```

<img width="100%" src="https://github.com/iAzski/iAzski/raw/main/console.svg?v=fuji-sunset" alt="Aziz • Networks, code and defense • Falling cherry blossoms beside Mount Fuji at sunset" />

<p align="center"><a href="https://iazski.github.io/"><b>Live portfolio ↗</b></a>　 /　 <a href="https://www.linkedin.com/in/abdulaziz-m-rajab/">LinkedIn</a>　 /　 <a href="https://github.com/iAzski/iAzski/blob/main/lab.py"><b>Python lab</b></a>　 /　 <a href="https://github.com/iAzski/iAzski/blob/main/test_lab.py">Tests</a>　 /　 <a href="https://www.instagram.com/iazski/">Instagram</a>　 /　 <a href="https://www.tiktok.com/@iazski">TikTok</a></p>

## Hey, I'm Aziz 👋　 أهلاً　こんにちは

I troubleshoot mobile services at **stc** in Kuwait. I’ve worked on **Oracle E-Business Suite** at Aayan, and I’m now studying for the **CCNA**. My favorite problems start with something simple like *“the text arrived, but the code already expired.”*

I’m interested in defensive security, especially how incident responders use timing and network evidence to distinguish a service fault from suspicious activity.

## Languages

`C`　`C++`　`Java`　`Python`　`SQL`

### `~/lab`　Interactive projects

[Try all four demos in your browser](https://iazski.github.io/#lab), including a login analyzer that flags repeated failures followed by a successful sign-in using fictional events.

**Three Python exercises you can run offline**

| Command | What you’ll see |
| :-- | :-- |
| `subnet 192.0.2.30/27` | The exact bit where the network ends and the host begins |
| `delay 2 134` | How a 120-second code ended up 14 seconds late |
| `kana` | Five random Japanese digits in hiragana. Type the number you see. |

```bash
git clone https://github.com/iAzski/iAzski.git
cd iAzski
python lab.py subnet 192.0.2.30/27
python lab.py delay 2 134
python lab.py kana
```

<details>
<summary><b>View sample output and run the tests</b></summary>

```text
Network  192.0.2.0/27   Mask  255.255.255.224
Bits     110000000000000000000010000|11110  (network|host)
Hosts    192.0.2.1 to 192.0.2.30  (30)
```

Use Python 3.9+ and run `python -m unittest -v` from the repository folder. All three commands use the standard library. The examples use fictional data.

</details>

### `~/cases`　Network notebook

<details>
<summary><strong>01 &nbsp; / &nbsp; Two devices, one switch, no reply</strong> &nbsp; · &nbsp; Subnetting</summary>

A laptop at `192.0.2.30/27` needs to reach a printer at `192.0.2.33/27`. Both are on the same VLAN. Neither has a gateway or a route to the other subnet. Why does the print job fail?

**Follow the packet.** A /27 splits the last octet into blocks of 32. The laptop belongs to `192.0.2.0/27`. The printer belongs to `192.0.2.32/27`. The laptop treats the printer as off-link and has no route to it, so the laptop can’t send the packet.

**What I’d check first.** Compare the address plan with both devices’ masks and routes. If the separation is intentional, check the router and access policy. If both belong in the first subnet, assign the printer an available address in that subnet.

</details>

<details>
<summary><strong>02 &nbsp; / &nbsp; A verification text arrives too late</strong> &nbsp; · &nbsp; Telecom</summary>

In this fictional example, a code expires after 120 seconds. All clocks use UTC.

| Event | Time | Elapsed |
| --- | --- | ---: |
| App issues code | 09:00:00 | 0 s |
| Messaging provider accepts it | 09:00:02 | 2 s |
| Handset receives it | 09:02:14 | 134 s |

**What the timestamps tell us.** The code arrived 14 seconds after expiry. The longest gap was the 132 seconds between provider acceptance and handset receipt.

**What’s still unknown.** Those two timestamps alone can’t isolate a provider queue, carrier delay or handset connectivity problem. I’d compare the provider’s delivery events with the handset timeline using a message ID, keeping the code itself out of the logs.

</details>

<details>
<summary><strong>03 &nbsp; / &nbsp; An alert points to a cloud provider</strong> &nbsp; · &nbsp; Incident triage</summary>

A fictional login alert shows a source IP registered to a cloud provider. Does that identify who tried to sign in?

**What I know.** The registration identifies the network operator. A customer workload, a shared gateway or a VPN could all produce traffic from that address.

**What I’d check.** Match the UTC timestamp and request ID to sign-in logs. Compare the device, session history and authentication outcome with the account’s usual activity. Keep the operator and the person behind the event separate in the incident notes.

</details>

### `~/studio`　After hours

I make tech videos about desk setups and camera gear. My desk has a **49″ OLED ultrawide**, a white **HYTE Y70** build and an **RTX 5070 Ti**. I’m also learning Japanese, which explains the unexpected vocabulary quiz in a networking repo.

<details>
<summary><kbd>↑ ↑ ↓ ↓ ← → ← → B A</kbd>　Unlock a bonus level</summary>

**Read the last octet.** What number does `00011001` represent?

<details>
<summary>Reveal the answer</summary>

**25** = 16 + 8 + 1　·　**٢٥**　·　**二十五** (にじゅうご)

</details>
</details>

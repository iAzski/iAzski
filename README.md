# أهلاً  ·  I'm Aziz

**Telecom troubleshooting & software development**  /  Kuwait

At **stc**, I work on service issues like roaming failures and delayed verification messages. I’ve also worked on **Oracle E-Business Suite** at Aayan. Both roles taught me to start with one question. *Where did the expected behavior change?*

I’m studying networking for the **CCNA** and exploring how to tell a security incident from an ordinary service failure.

## Network notebook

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

## Away from the terminal

I make short videos about desk setups and camera gear, and I’m learning Japanese. You can find me on [Instagram](https://www.instagram.com/iazski/) and [TikTok](https://www.tiktok.com/@iazski).

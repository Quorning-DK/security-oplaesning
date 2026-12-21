# Lecture 2: Network Security — "Network (in)security" (01/09)

- **Files**:
  - [sources/network-security-slides.md](sources/network-security-slides.md): the main slide deck, 72 slides ("Network (in)security", adapted from slides by Søren Debois and Marco Carbone). Goes through the stack one layer at a time (physical → data link → network → transport → application), then covers DoS.
  - [sources/network-security.md](sources/network-security.md): the in-class quiz, 6 multiple-choice questions plus an empty leaderboard page. No answers are given; see [Quiz](#quiz) below.
  - [sources/spoofing-overview-current-spoofing-threats-893.md](sources/spoofing-overview-current-spoofing-threats-893.md): required reading. N. Riser, "Spoofing: An Overview of Some the Current Spoofing Threats", SANS GIAC paper, 2001 (6 pages). Covers IP, ARP, Web and DNS spoofing.
  - [course-README.md](course-README.md): course page with the reading list, extra reading, and the Kali and Wireshark exercises.

## Overview of the pensum

- **Security goals (CIA)** from Lecture 1: confidentiality, integrity, availability. Every attack in this lecture is classified by which goal it breaks.
- **Dolev-Yao attacker**: has complete control of the network and can intercept, replay, transform, insert and delete messages. **Cannot guess secrets**, so the defence is cryptography. Compare the book's off-path / on-path / in-path (MITM) attackers.
- **The channel model**: processes communicate over channels that can drop, reorder, duplicate or corrupt messages (omission and Byzantine failures). Checksums, ACKs with timeouts and retransmission, and sequence numbers handle *accidental* failures. They are not security mechanisms.
- **Layering and encapsulation**: OSI 7 layers vs. the 5-layer Internet stack. Each layer adds a header. Know which protocol sits on which layer: HTTP/DNS/SMTP/FTP; TCP/UDP; IP/ICMP; 802.3/802.11/Bluetooth. ARP and DHCP sit between layers.
- **Physical layer**: broadcast with no guarantees, so it allows eavesdropping, tampering, DoS by noise, and injection.
- **Data-link layer**: MAC addresses and a CRC checksum, which is not cryptographic. Hubs broadcast. Switches learn a MAC→port table, and **MAC flooding** fills that table so the switch falls back to broadcasting.
- **Network layer (IPv4)**: best-effort delivery and IP header fields. **IP spoofing** means forging the source address, which is a blind attack used against IP-based trust and for DoS. **ARP spoofing/cache poisoning** redirects traffic (MITM). **DHCP starvation**, plus DHCP spoofing in the book.
- **Transport layer (TCP)**: 3-way handshake, sequence and ACK numbers, flags (SYN/ACK/RST/FIN...). A connection is identified by (ip1, port1, ip2, port2). Attacks: **TCP sequence prediction / session hijacking**, **RST injection**, **SYN flood**.
- **Application layer**: DNS turns names into IPs over UDP. DNS spoofing and cache poisoning are covered in the Riser reading and book §32.
- **DoS**: attacks consume bandwidth, system resources or application resources. Know ping flood, UDP flood, SYN flood/spoofing, IP fragmentation, **DDoS with botnets** (zombies, C&C) and **amplification/reflection** (e.g. DNS "ANY" to open resolvers with a spoofed victim source IP).
- **DoS defences**: DoS cannot be fully prevented (legitimate floods: "Slashdot effect"). Firewalls can block unsolicited replies and outside broadcasts. **RFC 2827 ingress filtering** stops spoofing at the ISP. **SYN cookies** keep the state in the SYN-ACK sequence number. CAPTCHAs protect application resources.

## Slide-by-slide map

The main deck is network-security-slides (72 slides).

| Slides | Topic | Textbook section(s) | Notes |
|---|---|---|---|
| 1-3 | Title, "Review", feedback request | — | admin |
| 4-6 | Review of Lecture 1: CIA goals, security principles (simplicity, open design, compartmentalisation, least privilege, fail-safe defaults, complete mediation, no single failure) | [§1.6](../../book/01-security-principles.md), [§1.8](../../book/01-security-principles.md), [§1.10](../../book/01-security-principles.md), [§5.6](../../book/05-introduction-to-cryptography.md) | The book has no single CIA definition. §5.6 covers confidentiality and integrity, and availability is described in [§34.1](../../book/34-denial-of-service-dos.md). See also Stallings ch. 1 in [stallings/exercises.md](../../stallings/exercises.md). |
| 7-8 | Plan, and the protocol stack (Application/Transport/Network/Data link/Physical with example protocols; ARP and DHCP on the side) | [§25.2](../../book/25-introduction-to-networking.md) | The slide stack has 5 layers. The book uses OSI numbering plus "6.5 Secure Transport". |
| 9-12 | WWW: URL syntax, HTTP request/reply, static vs dynamic resources, proxies | [§18.1–18.3](../../book/18-introduction-to-the-web.md) | Motivation only |
| 13-16 | Terminology: processes, hosts and channels; channel failures (omission, Byzantine); checksums, ACKs with timeouts and retransmission, sequence numbers | [§30.4](../../book/30-tcp-and-udp-transport-layer.md) (ACKs, retransmission, sequence numbers); [§25.5](../../book/25-introduction-to-networking.md) (best-effort) | The channel failure model is **slides only** (distributed-systems terminology) |
| 17 | Fundamental models: interaction, failure and security models; "the enemy" copies or alters m | [§25.6](../../book/25-introduction-to-networking.md) | |
| 18-19, 27 | **Dolev-Yao adversary**: intercept, replay, transform, insert, delete. Cannot guess secrets. | [§25.6](../../book/25-introduction-to-networking.md) (closest match: in-path/MITM); [§5.4](../../book/05-introduction-to-cryptography.md) (Mallory) | The term "Dolev-Yao" is **not in the textbook**; slides only |
| 20-21 | OSI 7 layers; each layer adds a header (encapsulation) | [§25.2](../../book/25-introduction-to-networking.md), [§25.3](../../book/25-introduction-to-networking.md) | |
| 22-28 | **Physical layer**: binary transmission, broadcast (802.3), hub, no guarantees. Attacks: eavesdropping, tampering, DoS by noise, injection | [§25.1](../../book/25-introduction-to-networking.md), [§26.2](../../book/26-arp-wired-local-networks.md) (hub, broadcast, promiscuous mode) | Slides 23-24 are pictures (two laptops on a wire) |
| 29-32 | **Data-link layer**: frames between directly linked hosts, MAC addresses, CRC checksum, switches vs hubs, the 802.3 Ethernet frame layout (preamble, MAC dst/src, payload up to 1500 B, 32-bit CRC FCS) | [§25.4](../../book/25-introduction-to-networking.md) (MAC addresses), [§26.2](../../book/26-arp-wired-local-networks.md) | The frame layout and CRC are **slides only** |
| 33-35 | Data-link attacks: CRC is not a cryptographic check (tampering), MAC spoofing/injection, eavesdropping, **MAC flooding** of the switch table; table example (MAC→link) | [§26.2](../../book/26-arp-wired-local-networks.md) (MAC spoofing on a hub), [§26.5](../../book/26-arp-wired-local-networks.md) (switches), [§8.1](../../book/08-message-authentication-codes-macs.md) (why integrity needs a MAC) | MAC flooding is **not in the textbook**; slides only |
| 36-39 | **Network layer**: IPv4, IP addresses, best-effort delivery (duplication, reordering), next-hop routing, BGP/ARP/DHCP, MTU and fragmentation, IPv4 header fields | [§25.4](../../book/25-introduction-to-networking.md), [§25.5](../../book/25-introduction-to-networking.md), [§29.3](../../book/29-bgp-ip-routing.md) (BGP), [§26.3](../../book/26-arp-wired-local-networks.md) (ARP), [§27.2](../../book/27-dhcp.md) (DHCP) | The IPv4 header, MTU and fragmentation are **not in the textbook**; slides only |
| 40-42 | "Let's break it", mapped to CIA. **Spoofing**: ARP cache poisoning, IP spoofing, DHCP starvation | [§26.4](../../book/26-arp-wired-local-networks.md) (ARP spoofing), [§27.4](../../book/27-dhcp.md) (DHCP spoofing) | Riser reading p.3-4 (ARP). DHCP *starvation* is **not in the textbook** (the book covers DHCP *spoofing*). |
| 43 | **IP spoofing** diagram: the attacker 1.1.1.1 sends with spoofed source 3.3.3.3 (trusted host) to victim 2.2.2.2. Replies go to the trusted host, which "might be target of DoS". | [§25.6](../../book/25-introduction-to-networking.md) (all adversaries can spoof headers), [§34.1](../../book/34-denial-of-service-dos.md) | Riser reading p.2-3 explains the full trust-relationship attack |
| 44 | Local DoS: ARP cache poisoning, DHCP starvation | [§26.4](../../book/26-arp-wired-local-networks.md) | Slides only (the book does not frame these as DoS) |
| 45 | Remote DoS: ping flood, IP fragmentation attack, distributed attack | [§34.4](../../book/34-denial-of-service-dos.md) (DDoS) | Ping flood and fragmentation attacks are **not in the textbook** |
| 46-48 | **TCP**: connection-oriented, reliable stream, sequence/ACK numbers, timeouts, state machine, flow/congestion control. 3-way handshake. Connection = (ip1, port1, ip2, port2). | [§30.2](../../book/30-tcp-and-udp-transport-layer.md), [§30.4](../../book/30-tcp-and-udp-transport-layer.md), [§30.5](../../book/30-tcp-and-udp-transport-layer.md) | The book uses a 5-tuple that includes the protocol |
| 49-50 | TCP header and flags (URG, ACK, PSH, RST, SYN, FIN; NS/CWR/ECE) | [§30.4](../../book/30-tcp-and-udp-transport-layer.md) | Flag meanings are listed on the slide |
| 51 | **TCP sequence prediction / hijack**: sniff the sequence numbers, kill B's end, spoof packets to A | [§30.6](../../book/30-tcp-and-udp-transport-layer.md), [§30.7](../../book/30-tcp-and-udp-transport-layer.md) (random ISN) | Riser p.2 (Mitnick/Shimomura-style IP spoofing with sequence guessing) |
| 52 | **TCP RST attack**: spoof a packet with RST=1 | [§30.6](../../book/30-tcp-and-udp-transport-layer.md) (RST injection) | |
| 53 | **TCP SYN flood**: many SYNs, cheap for the attacker, ties up the server's buffers | [§34.3](../../book/34-denial-of-service-dos.md) | |
| 54-55 | Application layer: DNS lookup over UDP; you must know a nameserver | [§32.1](../../book/32-dns.md), [§32.2](../../book/32-dns.md), [§32.4](../../book/32-dns.md) (lookup), §32.3 message format inside [32-dns.md](../../book/32-dns.md) | Riser p.5 (DNS spoofing). See also [§32.6](../../book/32-dns.md) |
| 56-57 | "All layers / All broken" | [§25.6](../../book/25-introduction-to-networking.md) | |
| 58-60 | **Denial of Service**: consumes network bandwidth, system resources, application resources | [§34.1](../../book/34-denial-of-service-dos.md), [§34.2](../../book/34-denial-of-service-dos.md) | |
| 61 | **Ping flood** demo: `ping -f -s 65507` (max size, max rate); the target is not much affected | — | **Not in the textbook** (ICMP is never covered) |
| 62 | Source address spoofing for DoS: ping replies go to the sender, so the attacker spoofs the source; IPv4 header source field | [§34.1](../../book/34-denial-of-service-dos.md) | |
| 63 | **UDP flood**: aimed at a specific port, so the target sends a UDP reply or an ICMP message | [§30.3](../../book/30-tcp-and-udp-transport-layer.md) (UDP only) | The UDP flood itself is **not in the textbook** |
| 64 | **SYN spoofing**: leave the handshake hanging, which consumes server buffers | [§34.3](../../book/34-denial-of-service-dos.md) | |
| 65 | **DDoS**: zombies, botnet, hierarchy, IRC command-and-control | [§34.4](../../book/34-denial-of-service-dos.md), [§38.4](../../book/38-malware.md) (worms) | |
| 66-67 | **Amplification**: more than one reply per spoofed request; DNS "any" request 30 B gives a 150 B response; "factor 50x"; picture of open DNS resolvers with the victim's IP as source | — | **Not in the textbook**. See the pitfall about the arithmetic below. |
| 68 | Real-world DDoS sizes: 2002 400 Mbps … 2013 Spamhaus 300 Gbps, 2015 BBC 600 Gbps, 2018 GitHub 1.35 Tbps | — | Slides only |
| 69 | Defences: DoS cannot be fully prevented (Slashdot effect); firewall blocks unsolicited DNS replies (reflection); firewall blocks broadcasts from outside (smurf-style amplification) | [§34.4](../../book/34-denial-of-service-dos.md), [§35.3](../../book/35-firewalls.md) (stateful packet filter) | |
| 70 | Defences II: **RFC 2827 ingress filtering** at the ISP; **SYN cookies** (state in the SYN-ACK sequence number); CAPTCHAs against application-resource DoS | [§34.3](../../book/34-denial-of-service-dos.md) (SYN cookies), [§34.2](../../book/34-denial-of-service-dos.md) and [§24.1](../../book/24-captchas.md) (CAPTCHA) | RFC 2827 is **not in the textbook** (source: RFC 2827 / BCP 38) |
| 71-72 | Summary: attacks on the network stack, DoS | — | |

## Concept → where to read

| Concept | Slides | Textbook | Other source in this folder |
|---|---|---|---|
| CIA security goals | 4-5 | [§5.6](../../book/05-introduction-to-cryptography.md) (C, I); [§34.1](../../book/34-denial-of-service-dos.md) (availability) | — |
| Dolev-Yao attacker | 18-19, 27 | [§25.6](../../book/25-introduction-to-networking.md) (nearest: in-path/MITM) | quiz Q1 |
| Off-path / on-path / in-path attacker | (17) | [§25.6](../../book/25-introduction-to-networking.md), [§30.6](../../book/30-tcp-and-udp-transport-layer.md) | — |
| Channel failures (omission, Byzantine) and handling them | 13-16 | slides only; mechanisms in [§30.4](../../book/30-tcp-and-udp-transport-layer.md) | — |
| OSI layers and encapsulation/headers | 8, 20-21, 57 | [§25.2](../../book/25-introduction-to-networking.md), [§25.3](../../book/25-introduction-to-networking.md) | — |
| Physical layer and its attacks | 22-28 | [§25.1](../../book/25-introduction-to-networking.md), [§26.2](../../book/26-arp-wired-local-networks.md) | quiz Q2 |
| Hub vs switch, promiscuous mode / sniffing | 25, 30, 33 | [§26.2](../../book/26-arp-wired-local-networks.md), [§26.5](../../book/26-arp-wired-local-networks.md) | — |
| MAC address (48-bit, broadcast ff:ff:…) | 30-31, 35 | [§25.4](../../book/25-introduction-to-networking.md) | — |
| Ethernet frame, CRC/FCS | 31-33 | slides only (CRC ≠ MAC: [§8.1](../../book/08-message-authentication-codes-macs.md)) | quiz Q3 |
| MAC flooding | 33-35 | slides only | — |
| IPv4, best-effort delivery, header | 36-39, 62 | [§25.4](../../book/25-introduction-to-networking.md), [§25.5](../../book/25-introduction-to-networking.md) | — |
| MTU and IP fragmentation (attack) | 38, 45 | not in textbook | — |
| ARP and ARP spoofing / cache poisoning | 38, 42, 44 | [§26.3](../../book/26-arp-wired-local-networks.md), [§26.4](../../book/26-arp-wired-local-networks.md), [§26.5](../../book/26-arp-wired-local-networks.md) | Riser p.3-4; quiz Q4 |
| DHCP, DHCP spoofing, DHCP starvation | 38, 42, 44 | [§27.2](../../book/27-dhcp.md), [§27.4](../../book/27-dhcp.md), [§27.5](../../book/27-dhcp.md) (starvation not covered) | — |
| BGP / next-hop routing | 38 | [§29.3](../../book/29-bgp-ip-routing.md), [§29.4](../../book/29-bgp-ip-routing.md) | — |
| IP spoofing | 42-43, 62 | [§25.6](../../book/25-introduction-to-networking.md), [§34.1](../../book/34-denial-of-service-dos.md) | Riser p.2-3; quiz Q5 |
| Ports, UDP | 48, 55, 63 | [§30.2](../../book/30-tcp-and-udp-transport-layer.md), [§30.3](../../book/30-tcp-and-udp-transport-layer.md) | — |
| TCP, 3-way handshake, sequence/ACK numbers, flags | 47-50 | [§30.4](../../book/30-tcp-and-udp-transport-layer.md) | — |
| TCP sequence prediction / session hijacking | 51 | [§30.6](../../book/30-tcp-and-udp-transport-layer.md), [§30.7](../../book/30-tcp-and-udp-transport-layer.md) | Riser p.2 |
| TCP RST injection | 52 | [§30.6](../../book/30-tcp-and-udp-transport-layer.md) | — |
| SYN flood / SYN spoofing | 53, 64 | [§34.3](../../book/34-denial-of-service-dos.md) | quiz Q6 |
| SYN cookies | 70 | [§34.3](../../book/34-denial-of-service-dos.md) | — |
| DNS resolution | 55 | [§32.1](../../book/32-dns.md), [§32.2](../../book/32-dns.md), [§32.4](../../book/32-dns.md) | — |
| DNS spoofing / cache poisoning | (55) | [§32.5](../../book/32-dns.md)–[§32.7](../../book/32-dns.md) (outside the assigned 32.1-32.4) | Riser p.5 |
| Web spoofing | — | related: [§13.1](../../book/13-certificates.md) (MITM), [§23.1](../../book/23-ui-attacks-clickjacking.md) | Riser p.4-5 |
| Denial of service (bandwidth, system and application resources) | 58-60 | [§34.1](../../book/34-denial-of-service-dos.md), [§34.2](../../book/34-denial-of-service-dos.md) | — |
| Ping flood (ICMP) | 45, 61 | not in textbook | — |
| UDP flood | 63 | not in textbook | — |
| DDoS, botnets, C&C | 45, 65, 68 | [§34.4](../../book/34-denial-of-service-dos.md) | — |
| Amplification / reflection (DNS ANY, broadcast) | 66-67, 69 | not in textbook | — |
| Firewall as a DoS defence | 69 | [§35.1](../../book/35-firewalls.md)–[§35.3](../../book/35-firewalls.md) | — |
| Ingress filtering (RFC 2827) | 70 | not in textbook (RFC 2827 / BCP 38) | Riser p.3 ("disable external incoming packets with local source address") |
| CAPTCHA as a DoS defence | 70 | [§24.1](../../book/24-captchas.md), [§34.2](../../book/34-denial-of-service-dos.md) | — |
| Default-deny / stateful packet filter | — | [§35.2](../../book/35-firewalls.md), [§35.3](../../book/35-firewalls.md) | — |
| Passwords sniffed over plain HTTP (exercise) | 11 | [§14.1](../../book/14-passwords.md), [§14.2](../../book/14-passwords.md), [§18.2](../../book/18-introduction-to-the-web.md) | course-README exercises |

## Assigned reading and exercises

**Required reading (Berkeley)**: "Chapters 25, 26, 27, 30, 32.1-32.4, 34, 35"
- Ch 25: [Introduction to Networking](../../book/25-introduction-to-networking.md)
- Ch 26: [ARP (Wired Local Networks)](../../book/26-arp-wired-local-networks.md)
- Ch 27: [DHCP](../../book/27-dhcp.md)
- Ch 30: [TCP and UDP](../../book/30-tcp-and-udp-transport-layer.md)
- Ch 32.1–32.4: [DNS](../../book/32-dns.md), the sections on name servers, the hierarchy, message format and lookup. §32.3 "DNS Message Format" is plain text in the file, not a `###` heading.
- Ch 34: [Denial-of-Service](../../book/34-denial-of-service-dos.md)
- Ch 35: [Firewalls](../../book/35-firewalls.md)

**Required paper**: N. Riser, "Spoofing: An Overview of Some the Current Spoofing Threats", SANS 2001, in [sources/spoofing-overview-current-spoofing-threats-893.md](sources/spoofing-overview-current-spoofing-threats-893.md). It covers four kinds of spoofing:
- **IP spoofing**: a blind attack against address-based trust. Defences: disable source routing, and drop external packets that carry a local source address.
- **ARP spoofing**: tools such as ARPoison, Ettercap and Parasite. Defences: MAC binding, static ARP, arpwatch.
- **Web spoofing**: the attacker's server rewrites pages, even over SSL.
- **DNS spoofing**: a compromised server, racing forged replies with predictable IDs, or cache poisoning with a high TTL.

**Extra reading** (links only, no files here):
- Schneier, "The Security Mindset".
- Harris & Hunt, "TCP/IP security threats and attack methods" (1999).
- Ariyapperuma & Mitchell, "Security vulnerabilities in DNS and DNSSEC" (ARES 2007), §§1–3. The related book chapter is [ch 33 DNSSEC](../../book/33-dnssec.md).
- RFC 1180, "A TCP/IP Tutorial".

**Exercises**: none of these are Stallings problems, so there is nothing in [stallings/exercises.md](../../stallings/exercises.md) for this lecture. **There are no solutions in `sources/`.**
- *Setup*: install Kali Linux (VMware or VirtualBox image).
- *Kali warm-up*: practise `ls`, `ls -a`, `wc`, and `ls -1 | wc -l` on `/usr/bin`. Then `find` the file `password.lst` under `/usr/share`, count its passwords with `wc`, and `grep` for `password`, `123`, `password123`, `gangsta`, `computer-scientist`.
  - Background reading: dictionary/online guessing in [§14.4](../../book/14-passwords.md).
- *Network exercise (Wireshark)*:
  - Predict, then observe, the traffic when loading www.itu.dk. Expect DNS (UDP/53), the TCP handshake, and TLS on 443, probably after an HTTP→HTTPS redirect.
  - Compare with http://testasp.vulnweb.com/Login.asp. The key difference is that it uses **plain HTTP, so contents and credentials are visible in cleartext**. When you log in with fake credentials you can see them in the POST body.
  - Background reading: [§14.1/§14.2](../../book/14-passwords.md) (eavesdropping, and use TLS), [§18.2–18.5](../../book/18-introduction-to-the-web.md) (HTTP, GET vs POST) and [ch 31 TLS](../../book/31-tls.md).
  - Then: `ifconfig`, `ping`, and the Wireshark filter `http`.

## Quiz

From [sources/network-security.md](sources/network-security.md). No answer key is given, so all answers are ours.

| # | Question | Options | Answer | Ref |
|---|---|---|---|---|
| 1 | A Dolev-Yao attacker CANNOT… | transform / insert / delete messages / guess secrets | **Guess secrets** (our answer) | s.18-19 |
| 2 | The physical layer guarantees… | ordered reception / partial reliability / nothing / correct addressing | **Nothing** (our answer) | s.25-26 |
| 3 | The data-link layer is responsible for… | transmission of packets / message injection / stateful connectivity / reliable delivery | **Transmission of packets** between hosts on a physical link (our answer). It only gives "partial" reliability through checksums. | s.30; [§25.2](../../book/25-introduction-to-networking.md) |
| 4 | ARP spoofing enables… | traffic redirection to the attacker / DHCP starvation / DDoS / SYN flooding | **Traffic redirection to the attacker** (our answer) | s.42; [§26.4](../../book/26-arp-wired-local-networks.md); Riser p.4 |
| 5 | IP spoofing is an attack that… | affects local networks only / concerns the data-link layer / might lead to a DoS attack / concerns the transport layer | **Might lead to a DoS attack** (our answer). It is a network-layer attack and works remotely. | s.43, 62, 64; [§34.1](../../book/34-denial-of-service-dos.md) |
| 6 | The victim of a TCP SYN flood attack is… | switch / router / client / server | **The server** (our answer) | s.53, 64; [§34.3](../../book/34-denial-of-service-dos.md) |

## Gaps and pitfalls

- **Not in the textbook** (slides only): the Dolev-Yao model by name, the channel failure model (omission/Byzantine), the Ethernet frame and CRC, MAC flooding, the IPv4 header, MTU and fragmentation attacks, ICMP ping flood, UDP flood, DHCP *starvation*, amplification and reflection attacks, RFC 2827 ingress filtering, and the real-world DDoS numbers. For these the slides, Riser and RFC 2827 are the sources.
- **Amplification arithmetic trap (s.66-67)**: the slide says DNS request 30 B → response 150 B and "amplification factor 50x". 150/30 is **5x**. The 50x figure comes from the f5.com picture, where real ANY responses are much larger. On an exam, compute response size ÷ request size yourself.
- **Dolev-Yao vs the book's taxonomy**: Dolev-Yao = the book's **in-path / man-in-the-middle** attacker (read, modify, block, inject), plus "cannot break crypto / guess secrets". The book also has the weaker on-path (read only) and off-path (neither read nor modify, but can still spoof) attackers.
- **DHCP starvation ≠ DHCP spoofing**:
  - Starvation (slides) exhausts the server's address pool with fake requests, which is a DoS.
  - Spoofing (book §27.4) races a forged offer to become the gateway or DNS server, which is a MITM.
- **ARP spoofing is listed under both spoofing and local DoS on the slides.** Its main effect is MITM/redirection (quiz Q4 and §26.4). It becomes DoS if the attacker drops the redirected traffic.
- **What a switch table maps**: book §26.5 says a switch's cache keeps "IP address to MAC address pairings". Real switches map **MAC → port**, as on slide 35 (MAC → Link). MAC flooding attacks that MAC→port table.
- **"MAC" means two things**: a MAC address (layer 2) is not a Message Authentication Code (crypto, ch 8). CRC/FCS and the TCP/UDP checksums are **not** cryptographic, so they do not protect integrity against an attacker (s.33).
- **TCP connection identifier**: the slides use a 4-tuple (ip1, port1, ip2, port2). The book uses a 5-tuple that adds the protocol. Both are fine; the point is that one server port can carry many connections.
- **Layer numbering**:
  - The slides show both the OSI 7-layer model and a 5-layer stack.
  - The book uses OSI numbers with 5–6 obsolete and adds "6.5 Secure transport" (TLS).
  - ARP and DHCP fall between layers: the book puts ARP at layer 2 and DHCP at layers 2-3.
  - The slide stack puts ICMP at the network layer.
- **SYN flood vs SYN cookies**: the victim is the **server** (state/buffers), not the client or a router. SYN cookies encode the state in the server's ISN, so no memory is used until the final ACK. Book §34.3 says "Recall (from Chapter 31)" but the TCP handshake is in **Chapter 30**.
- **Why spoof in DoS**: ping replies would otherwise come back to the attacker (s.62). Spoofing also hides the attacker and defeats IP blacklists (§34.1). IP spoofing is *blind*: the attacker does not see replies (Riser p.3).
- **Sequence prediction (s.51) vs random ISNs (§30.7)**: hijacking works off-path only if the ISNs are predictable, as in historic BSD. On-path attackers can read the numbers, so only TLS helps against them.
- **DNS IDs**: Riser (2001) says DNS "sequence numbers are incremented by one". Modern resolvers use a random 16-bit ID plus source-port randomisation (§32.6–32.7). Don't quote the old behaviour as current.
- **CIA in the book**: the CS161 book defines Confidentiality, Integrity and *Authenticity* (§5.6), not Availability. The course and the slides use CIA with **Availability**, which is the goal that DoS breaks.

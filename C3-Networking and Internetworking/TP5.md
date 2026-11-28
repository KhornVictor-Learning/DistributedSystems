# Distributed Systems — Practical Work 05 (TP05)
## Chapter 3: Networking and Internetworking

> **Institution**: Institute of Technology of Cambodia (ITC / Techno)  
> **Department**: Information and Communication Engineering (GIC)  
> **Class**: I4-GIC-A / Semester 1  
> **Course**: Distributed Systems  
> **Lecturer**: Khem Thay  
> **Primary Source**: Lecture Slide Deck `C03.pdf` (*Networking and Internetworking*) & `C02.pdf` (*System Models*)  
> **Reference Textbook**: Coulouris, Dollimore, Kindberg, and Blair — *Distributed Systems: Concepts and Design (5th Edition)*, Addison-Wesley (2012)

---

## 📑 Table of Contents
1. [Question 1: What is a Gateway?](#question-1-what-is-a-gateway)
2. [Question 2: Explain the Main 5 Cryptographic Techniques in Detail](#question-2-explain-the-main-5-cryptographic-techniques-in-detail)
3. [Question 3: Explain the Differences Between Public and Private IP Addresses](#question-3-explain-the-differences-between-public-and-private-ip-addresses)
4. [Question 4: What are the Differences Between Telnet and SSH?](#question-4-what-are-the-differences-between-telnet-and-ssh)
5. [Question 5: Explain VPNs in Detail](#question-5-explain-vpns-in-detail)
6. [Question 6: How Does the Internet Routing Scheme Deal with Scalability?](#question-6-how-does-the-internet-routing-scheme-deal-with-scalability)
7. [Question 7: What is the Task of an Ethernet Switch? Explain in Detail](#question-7-what-is-the-task-of-an-ethernet-switch-explain-in-detail)
8. [Question 8: How Can We Be Sure No Two Computers on the Internet Have the Same IP Address?](#question-8-how-can-we-be-sure-no-two-computers-on-the-internet-have-the-same-ip-address)
9. [Question 9: Best Technique to Calculate Message Transmission Time and Procedure](#question-9-best-technique-to-calculate-message-transmission-time-and-procedure)
10. [Question 10: Main Types of Internet Security Threats](#question-10-main-types-of-internet-security-threats)
11. [Quick Exam Revision Summary Table](#quick-exam-revision-summary-table)

---

## Question 1: What is a Gateway?

### 📌 Problem Statement
> **"What is gateway?"**  
> *(Source: `TP05.pdf`, Question 1)*

### 📖 Lesson & Course Context (`C03.pdf`)
* **Slide 19**: Internetworks are built by interconnecting diverse LANs and WANs using **routers and gateways** so they act as a single virtual communication subsystem.
* **Slides 11 & 22**: A **firewall runs on a gateway**—a set of processes acting as the boundary gate into an intranet, applying the organization's security policy.
* **Slide 24**: **TCP and application-level gateway processes** typically run on a hardened separate computer called a **bastion**.

### 💡 Full Explanation
A **gateway** is a network node (hardware appliance, router, or software process) that acts as an **entrance, exit, and translator** between two distinct networks—especially when those networks use different protocols, addressing schemes, or security domains.

Unlike a simple Layer 2 switch (which only forwards frames inside one local network), a gateway can operate across **multiple layers of the protocol stack**:
1. **Default Gateway (Network-Layer / Router Gateway — Layer 3)**:
   * Connects a private LAN subnet to external networks or the Internet.
   * Receives traffic destined outside the local subnet, performs **IP routing** and **NAT (Network Address Translation)**, and forwards packets onward.
2. **Security Gateway / Firewall (Slides 11, 22–25)**:
   * Sits at the boundary between an organization's trusted intranet and the untrusted Internet.
   * Enforces **service control** (allowed ports/protocols), **behavior control** (payload/spam inspection), and **user control**.
3. **Application-Level Gateway (Proxy / API Gateway — Layer 7, Slide 24)**:
   * Runs on a **bastion host** or proxy server and terminates/translates application protocols (e.g., translating external HTTPS/REST JSON requests into internal gRPC, SOAP, or database calls, or filtering HTTP/SMTP traffic).

### 📊 Flowchart
```mermaid
flowchart LR
    subgraph Intranet["Protected Intranet (Private LAN)"]
        PC["Client Host 192.168.1.20"]
        SW["Ethernet Switch"]
        PC --> SW
    end

    subgraph GW["Gateway Boundary (Router + Firewall + Bastion)"]
        L3["Default Gateway / NAT + IP Filter"]
        L7["Application-Level Gateway (Bastion Proxy)"]
        L3 --> L7
    end

    Internet["Public Internet"]
    Ext["External Web / Cloud Service"]

    SW -->|"1. Unknown destination -> Default Gateway"| L3
    L7 -->|"2. Filtered & translated traffic"| Internet
    Internet --> Ext
```

### 🌟 Real-Life Example
* **Home / Campus Wi-Fi Router (`192.168.1.1`)**: When your laptop on campus Wi-Fi wants to load `google.com`, `google.com` is not on the local LAN. Your OS sends the packet to the **default gateway** (the campus router), which checks firewall rules, translates your private IP to a public IP, and forwards the packet onto the ISP's network.
* **Enterprise API Gateway (e.g., AWS API Gateway / Nginx)**: Mobile banking apps send HTTPS/REST JSON requests to a bank's public API Gateway, which authenticates the user and translates those requests into internal binary microservice calls behind the firewall.

### 🌐 Browser Photos & Diagrams

**Gateway firewall schematic** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Gateway_firewall.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/e/eb/Gateway_firewall.svg/960px-Gateway_firewall.svg.png" alt="Gateway firewall schematic" width="600" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**Dual-router DMZ / Bastion gateway diagram (matches Slide 22)** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:DMZ_network_diagram_2_firewall.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/6/60/DMZ_network_diagram_2_firewall.svg/960px-DMZ_network_diagram_2_firewall.svg.png" alt="Dual-router DMZ Bastion gateway diagram" width="600" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**Real enterprise router hardware (serving as an edge gateway)** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Router_Cisco_1900_series.jpg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/3/35/Router_Cisco_1900_series.jpg/960px-Router_Cisco_1900_series.jpg" alt="Cisco 1900 series router hardware" width="550" style="border-radius: 6px;" />

---

## Question 2: Explain the Main 5 Cryptographic Techniques in Detail

### 📌 Problem Statement
> **"Explain the main 5 cryptographic techniques in detail."**  
> *(Source: `TP05.pdf`, Question 2)*

### 📖 Lesson & Course Context (`C03.pdf`)
* **Slide 11**: To deploy distributed applications securely across firewalls and untrusted networks, we need **end-to-end authentication, privacy, and security**, achieved with **cryptographic techniques**.
* **Slide 26**: VPNs build cryptographically protected channels using shared **cryptographic keys**. *(The 5 classic primitives below expand on this from Coulouris Ch. 11 / network security fundamentals.)*

### 💡 Full Explanation
Distributed systems rely on **five core cryptographic techniques** working together:

1. **Symmetric-Key Encryption (Secret-Key Cryptography)**
   * **How it works**: Both the sender and receiver share the **exact same secret key ($K$)** to encrypt plaintext ($C = E_K(M)$) and decrypt ciphertext ($M = D_K(C)$).
   * **Common algorithms**: **AES** (128/256-bit), **ChaCha20**.
   * **Strengths & Weakness**: Extremely fast in hardware/software, ideal for encrypting large data streams (VPN tunnels, HTTPS traffic, video). Its main weakness is **key distribution**: safely sharing $K$ over an untrusted Internet without an eavesdropper stealing it.

2. **Asymmetric-Key Encryption (Public-Key Cryptography)**
   * **How it works**: Uses a mathematically linked **key pair**: a **Public Key ($K_{\text{pub}}$)** that anyone can see, and a **Private Key ($K_{\text{priv}}$)** kept strictly secret by the owner. Data encrypted with $K_{\text{pub}}$ can **only** be decrypted with $K_{\text{priv}}$.
   * **Common algorithms**: **RSA**, **ECC (Elliptic Curve Cryptography)**, **Diffie-Hellman (key agreement)**.
   * **Strengths & Weakness**: Solves the key-distribution problem over open networks because private keys are never transmitted. However, it is much slower than symmetric encryption—so in practice, asymmetric crypto is used during a **handshake** to safely exchange a temporary **symmetric session key**.

3. **Cryptographic Hash Functions (Message Digests)**
   * **How it works**: A one-way mathematical function $h = H(M)$ that compresses a message of **any size** into a **fixed-length fingerprint** (e.g., 256 bits).
   * **Essential properties**:
     * *Deterministic*: Same input always produces the exact same hash.
     * *Preimage resistant (One-way)*: Practically impossible to reverse $h$ back into $M$.
     * *Collision resistant*: Practically impossible to find two different inputs $M_1 \ne M_2$ where $H(M_1) = H(M_2)$.
     * *Avalanche effect*: Changing even 1 bit of $M$ completely scrambles $h$.
   * **Common algorithms**: **SHA-256**, **SHA-3**.
   * **Purpose**: Guarantees **data integrity** (detecting corruption or tampering) and protects stored passwords.

4. **Digital Signatures**
   * **How it works**: Combines hashing and asymmetric cryptography:
     * **Signing (Sender)**: Computes $h = H(M)$, then signs the digest using the sender's **Private Key**: $\text{Sig} = \text{Sign}_{K_{\text{priv}}}(h)$.
     * **Verification (Receiver)**: Independently computes $H(M)$ and verifies $\text{Sig}$ using the sender's **Public Key**. If they match, the message is authentic and untouched.
   * **Guarantees**: **Authentication** (proves sender identity), **Integrity** (proves no tampering), and **Non-repudiation** (the sender cannot deny sending it).

5. **Digital Certificates & PKI (Public Key Infrastructure)**
   * **Problem solved**: Even with public keys, how do you verify that a public key claiming to belong to `bank.com` isn't actually an attacker's public key (Man-in-the-Middle attack)?
   * **How it works**: A trusted third party called a **Certificate Authority (CA)** (e.g., DigiCert, Let's Encrypt) verifies the organization's identity and issues an **X.509 Digital Certificate** binding the entity's domain/identity to its public key and expiration date—all **digitally signed by the CA's private key**.
   * Browsers and operating systems ship with trusted **Root CA public keys** to verify any valid certificate automatically.

### 📊 Flowchart
```mermaid
flowchart TD
    CA["5. Certificate Authority (CA)"] -->|"Signs X.509 Certificate binding Server Identity + Public Key"| ServerCert["Server Certificate"]
    Client["Client Browser"] -->|"Verifies CA Signature"| ServerCert
    Client <-->|"2. Asymmetric Handshake (RSA/ECC) exchanges Session Key"| Server["Server"]
    Client -->|"1. Symmetric Encryption (AES) for fast bulk data"| Server

    subgraph SignFlow["3 & 4. Integrity & Authentication"]
        Msg["Original Message M"] --> Hash["3. Hash Function (SHA-256)"]
        Hash --> Digest["Fixed Digest h"]
        Digest --> Sign["4. Sign with Sender Private Key"]
        Sign --> Verify["Receiver verifies with Sender Public Key"]
    end
```

### 🌟 Real-Life Example
* **Online Banking over HTTPS (TLS)**: When you visit your bank's website:
  1. Your browser checks the bank's **Digital Certificate (5)** signed by a trusted CA.
  2. Using **Asymmetric Cryptography (2)** (ECDHE/RSA), your browser and the bank safely agree on a shared secret session key.
  3. Account balances and passwords are encrypted at high speed with **Symmetric Encryption (1)** (AES-256-GCM).
  4. The server authenticates the handshake using a **Digital Signature (4)** computed over a **Cryptographic Hash (3)** (SHA-256) of the handshake transcript.

### 🌐 Browser Photos & Diagrams

**1. Symmetric encryption diagram** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Symmetric-key_cryptography.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a7/Symmetric-key_cryptography.svg/960px-Symmetric-key_cryptography.svg.png" alt="Symmetric-key cryptography diagram" width="480" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**2. Asymmetric / Public-key encryption diagram** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Public_key_encryption.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f9/Public_key_encryption.svg/960px-Public_key_encryption.svg.png" alt="Public-key encryption diagram" width="520" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**3. Cryptographic hash function diagram** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cryptographic_Hash_Function.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2b/Cryptographic_Hash_Function.svg/960px-Cryptographic_Hash_Function.svg.png" alt="Cryptographic hash function diagram" width="600" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**4. Digital signature signing and verification diagram** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Public_key_signing.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1e/Public_key_signing.svg/960px-Public_key_signing.svg.png" alt="Digital signature signing and verification diagram" width="540" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**5. PKI / Certificate Authority architecture** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Public-Key-Infrastructure.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/3/34/Public-Key-Infrastructure.svg/960px-Public-Key-Infrastructure.svg.png" alt="Public Key Infrastructure (PKI) architecture diagram" width="650" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

---

## Question 3: Explain the Differences Between Public and Private IP Addresses

### 📌 Problem Statement
> **"Explain the differences between public and private IP addresses."**  
> *(Source: `TP05.pdf`, Question 3)*

### 📖 Lesson & Course Context (`C03.pdf`)
* **Slide 25**: In a well-secured intranet using a screened subnet/bastion, "**the IP addresses of hosts in the intranet need not to be published to the outside world, and the addresses in the outside world need not be known to internal computers**."
* **Slide 26**: Distinguishes internal **intranet** addresses from **public Internet links**.

### 💡 Full Explanation
IPv4 addresses are divided into two fundamentally different scopes:

| Comparison Feature | Public IP Address | Private IP Address (RFC 1918) |
| :--- | :--- | :--- |
| **Scope & Uniqueness** | **Globally unique** across the entire Internet; no two active public endpoints share the same public IP (except Anycast). | **Locally unique** only inside one LAN/intranet; the exact same private IP can be reused in millions of separate homes/offices. |
| **Internet Routability** | **Routable** across the global Internet by ISP and backbone BGP routers. | **Non-routable** on the public Internet; ISP edge routers automatically drop packets with private source/destination IPs. |
| **Reserved IPv4 Ranges** | All valid unicast IPv4 addresses outside reserved ranges. | - Class A: `10.0.0.0/8` (`10.0.0.0` – `10.255.255.255`)<br>- Class B: `172.16.0.0/12` (`172.16.0.0` – `172.31.255.255`)<br>- Class C: `192.168.0.0/16` (`192.168.0.0` – `192.168.255.255`) |
| **Who Assigns It?** | Controlled hierarchically by **IANA → RIRs → ISPs** (paid/leased). | Assigned locally and **free** by your own router (DHCP) or network admin. |
| **How It Reaches the Internet** | Direct end-to-end IP routing. | Requires **NAT (Network Address Translation)** on the gateway router to rewrite private source IPs into the router's public IP. |
| **Exposure & Security** | Directly exposed to Internet port scans and external attacks unless firewalled. | Naturally shielded behind NAT/firewall; external attackers cannot initiate a direct connection to a private IP. |

### 📊 Flowchart
```mermaid
flowchart LR
    subgraph LAN["Private Home / Campus LAN (RFC 1918)"]
        Laptop["Laptop 192.168.1.10:51234"]
        Phone["Phone 192.168.1.11:54321"]
    end

    Router["Gateway Router (NAT Table + Firewall) Public IP: 203.0.113.5"]
    Internet["Public Internet (Drops 192.168.x.x)"]
    Server["Web Server (Public IP: 93.184.216.34:443)"]

    Laptop -->|"Src: 192.168.1.10:51234"| Router
    Phone -->|"Src: 192.168.1.11:54321"| Router
    Router -->|"Rewrites Src -> 203.0.113.5:60001 / 60002"| Internet
    Internet --> Server
```

### 🌟 Real-Life Example
* On your home Wi-Fi, your laptop might have `192.168.1.10` and your phone `192.168.1.11`. Your friend across town **also** has `192.168.1.10` on their laptop! Neither interferes with the other because those private IPs remain inside each local LAN. When you browse YouTube, your router uses **NAT** to swap `192.168.1.10` with the single **public IP** assigned by your ISP (e.g., `175.100.20.14`) and maps ports so replies return to the right device.

### 🌐 Browser Photos & Diagrams

**NAT Private-to-Public translation diagram** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:NAT_Concept-en.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c7/NAT_Concept-en.svg/960px-NAT_Concept-en.svg.png" alt="NAT private-to-public IP translation diagram" width="600" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**Private LAN to Internet NAT schema** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Internet-images-nat-schema.png))

<img src="https://upload.wikimedia.org/wikipedia/commons/7/7c/Internet-images-nat-schema.png" alt="Private LAN to Internet NAT schema" width="500" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

---

## Question 4: What are the Differences Between Telnet and SSH?

### 📌 Problem Statement
> **"What are the differences between Telnet and SSH?"**  
> *(Source: `TP05.pdf`, Question 4)*

### 📖 Lesson & Course Context (`C03.pdf`)
* **Slides 10–11 & 23**: Firewalls enforce **Service Control** (blocking unsafe protocols like Telnet while permitting secure services), and distributed systems rely on **cryptographic techniques** for end-to-end authentication, privacy, and security.

### 💡 Full Explanation
Both **Telnet** and **SSH** are client-server application protocols used to open a remote command-line terminal session over TCP/IP, but they differ fundamentally in security:

1. **Telnet (Teletype Network — RFC 854)**
   * Designed in 1969 when networks were small and trusted.
   * Uses **TCP Port 23**.
   * **Zero encryption**: Every keystroke, username, password, and output travels in **unencrypted plaintext**.
   * **No integrity or server identity verification**: Anyone on the network path can sniff credentials or tamper with commands in flight.
   * **Modern status**: **Deprecated** for remote server administration.

2. **SSH (Secure Shell — RFC 4251)**
   * Designed in 1995 as a cryptographic replacement for Telnet.
   * Uses **TCP Port 22**.
   * **Full encryption**: Negotiates session keys via Diffie-Hellman / ECDH and encrypts the entire terminal stream with symmetric ciphers (AES, ChaCha20).
   * **Strong authentication**: Verifies the **server's host key** and supports **public-key authentication** (`~/.ssh/authorized_keys`) in addition to passwords.
   * **Integrity & Extra Capabilities**: Uses HMAC/AEAD tags to detect packet modification/replay, and supports **SCP/SFTP** file transfer plus **encrypted port forwarding/tunneling**.

| Attribute | Telnet | SSH (Secure Shell) |
| :--- | :--- | :--- |
| **Default Port** | TCP **23** | TCP **22** |
| **Data Encryption** | **None** (100% plaintext) | **Strong encryption** (AES-GCM, ChaCha20) |
| **Packet Sniffing Risk** | **Critical**: Sniffers read passwords directly. | **Protected**: Sniffers see only unreadable ciphertext. |
| **Authentication** | Plaintext username/password only | Public/private key pairs, certificates, 2FA, or encrypted password |
| **Integrity Check** | None (vulnerable to MITM injection) | Cryptographic MAC / AEAD prevents tampering & replay |
| **Extra Features** | Terminal text only | SFTP/SCP file transfer, X11 forwarding, encrypted TCP tunnels |

### 📊 Flowchart
```mermaid
flowchart TD
    subgraph TelnetFlow["Telnet (Port 23) - Insecure Plaintext"]
        T1["User types: root / MyPass123"] -->|"Plaintext TCP Packets"| TSniff["Attacker with Wireshark reads: root / MyPass123"]
        TSniff --> T2["Remote Server"]
    end

    subgraph SSHFlow["SSH (Port 22) - Encrypted & Authenticated"]
        S1["User runs: ssh -i id_ed25519 user@server"] -->|"1. Host Key Verification + Key Exchange"| S2["Remote Server"]
        S1 -->|"2. Encrypted Ciphertext: 9f8a#c2!x..."| SSniff["Attacker with Wireshark sees unreadable ciphertext"]
        SSniff --> S2
    end
```

### 🌟 Real-Life Example
* **Managing a Cloud Linux Server from a Café**: If an administrator uses **Telnet** on public café Wi-Fi to log into a server, anyone on the same Wi-Fi running Wireshark can immediately read the root username and password. Using **SSH** (`ssh -i server-key.pem ubuntu@54.169.10.5`), the Wi-Fi carries only encrypted traffic and authentication relies on asymmetric cryptographic keys.

### 🌐 Browser Photos & Diagrams

**SSH client-server architecture diagram** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:SSH_diagram.png))

<img src="https://upload.wikimedia.org/wikipedia/commons/c/c8/SSH_diagram.png" alt="SSH client-server architecture diagram" width="650" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**SSH encrypted tunneling diagram** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:SSH-tunnel.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/8/89/SSH-tunnel.svg/960px-SSH-tunnel.svg.png" alt="SSH encrypted tunneling diagram" width="650" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**Wireshark packet analyzer screenshot (showing why unencrypted Telnet traffic is risky)** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Wireshark_3.6_screenshot.png))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cf/Wireshark_3.6_screenshot.png/960px-Wireshark_3.6_screenshot.png" alt="Wireshark packet capture screenshot" width="700" style="border-radius: 6px;" />

---

## Question 5: Explain VPNs in Detail

### 📌 Problem Statement
> **"Explain VPNs in detail."**  
> *(Source: `TP05.pdf`, Question 5)*

### 📖 Lesson & Course Context (`C03.pdf`, Slide 26)
* **Slide 26** directly defines VPNs:
  * *"VPNs extend the **firewall protection** by using **cryptographically protected secure channels at IP level**."*
  * *"VPNs are used for **individual external users** to implement **secure connections between intranets** located at different sites using **public Internet links**."*
  * **Slide 26 Example**: *"a staff member need to connect to the organization's intranet via an ISP. Once connected, he can have the same capabilities as a user inside the firewall. This can be achieved if their local host implements IP security. The local host holds 1 or more cryptographic keys that it shares with the firewall, and these are used to establish a secure channel at connection time."*

### 💡 Full Explanation
A **Virtual Private Network (VPN)** builds a private, encrypted virtual link across an untrusted public network (the Internet), extending the security boundary of a corporate/campus intranet to remote users or branch offices.

#### How a VPN Works (Tunneling & Encapsulation)
1. **Authentication & Key Exchange**: The remote host authenticates with the organization's firewall/VPN gateway using shared cryptographic keys, X.509 certificates, or user credentials (e.g., via **IKEv2** in IPsec or TLS handshake) to negotiate symmetric session keys.
2. **Encryption & Encapsulation (Sender)**:
   * The VPN client takes the **entire original private IP packet** (e.g., `Src: 10.8.0.5 -> Dst: 10.0.5.20`) and **encrypts** it + attaches an integrity authentication tag.
   * It wraps this encrypted inner packet inside a **new outer public IP packet** (`Src: Your Public ISP IP -> Dst: Company VPN Gateway Public IP`).
3. **Transit Over Public Internet**: ISP routers forward the packet using only the outer public header; the real internal IP addresses and application data stay invisible.
4. **Decapsulation & Decryption (VPN Gateway)**: The firewall/VPN gateway strips the outer header, verifies integrity, decrypts the inner packet, applies intranet firewall rules, and forwards the original packet onto the private LAN.

#### Two Primary VPN Architectures
* **Remote-Access VPN**: Connects individual remote users (laptops/phones) to an organization's intranet via an ISP (Slide 26's staff-member scenario).
* **Site-to-Site VPN**: Connects two office gateway routers over the Internet so separate branch offices act as one seamless intranet.

#### Common VPN Protocols
* **IPsec (Layer 3 — "IP security" on Slide 26)**:
  * **ESP (Encapsulating Security Payload)**: Provides confidentiality (encryption) and integrity/authentication.
  * **AH (Authentication Header)**: Provides authentication/integrity without encryption.
  * Supports **Tunnel Mode** (wraps entire original IP packet inside a new IP header) and **Transport Mode** (encrypts only payload).
* **SSL/TLS VPNs (OpenVPN)** & **WireGuard**: Modern VPN protocols running over UDP/TCP that traverse NAT routers cleanly.

### 📊 Flowchart
```mermaid
flowchart LR
    subgraph Remote["Remote Staff Laptop"]
        App["App sends packet to 10.0.5.20"]
        VPNClient["VPN Client (IPsec / WireGuard)"]
        App --> VPNClient
    end

    Internet["Public ISP & Untrusted Internet (Sees only Encrypted Outer Packet)"]

    subgraph Corp["Organization Network"]
        Firewall["Firewall / VPN Gateway (Decrypts & Strips Outer Header)"]
        Intranet["Internal Intranet Server (10.0.5.20)"]
        Firewall -->|"Original Private Packet"| Intranet
    end

    VPNClient -->|"Outer: Public IP -> Gateway + Encrypted Inner Packet"| Internet
    Internet --> Firewall
```

### 🌟 Real-Life Example
* **Remote University / Enterprise Intranet Access**: A staff member working from a hotel in Siem Reap needs access to an internal university finance/database server (`10.20.1.50`) that is blocked from the public Internet by the firewall. Using **WireGuard / OpenVPN / Cisco AnyConnect**, they establish a cryptographically protected tunnel to the campus firewall—gaining full internal access just like sitting on campus, while hotel Wi-Fi sniffers see only encrypted packets.

### 🌐 Browser Photos & Diagrams

**IPsec ESP Tunnel vs. Transport Mode encapsulation diagram** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ipsec-esp-tunnel-and-transport.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/6/64/Ipsec-esp-tunnel-and-transport.svg/960px-Ipsec-esp-tunnel-and-transport.svg.png" alt="IPsec ESP tunnel and transport mode diagram" width="700" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**IPsec VPN tunnel lifecycle diagram** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:IPSec_VPN-en.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/1/19/IPSec_VPN-en.svg/960px-IPSec_VPN-en.svg.png" alt="IPsec VPN tunnel lifecycle diagram" width="620" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

---

## Question 6: How Does the Internet Routing Scheme Deal with Scalability?

### 📌 Problem Statement
> **"The Internet is far too large for any router to hold routing information for all destinations. How does the Internet routing scheme deal with this issue?"**  
> *(Source: `TP05.pdf`, Question 6)*

### 📖 Lesson & Course Context (`C03.pdf`)
* **Slide 4**: The Internet is constructed from **many subnets** integrated into one communication subsystem.
* **Slide 9 (Scalability)**: "**Some changes to the addressing and routing mechanisms are in progress in order to handle the next phase of the Internet's growth.**"
* **Slides 16 & 19**: WANs link routers across organizations/continents; internetworks interconnect networks via routers and gateways.

### 💡 Full Explanation
Storing a separate routing entry for each of the billions of Internet devices would overwhelm router memory and flood the network with constant updates. The Internet solves this via a **4-part hierarchical routing architecture**:

1. **Routing by Network Prefix (Subnet), Not Individual Host**:
   * IP addresses are split into a **Network Prefix** and a **Host ID**. Routers only track routes to **network blocks/subnets**, never individual client hosts across the world.
2. **Autonomous Systems (AS) & Two-Level Routing**:
   * The Internet is partitioned into tens of thousands of independently managed networks called **Autonomous Systems** (ISPs, universities, cloud providers).
   * **Interior Gateway Protocols (IGPs)** such as **OSPF** or **IS-IS** route packets *within* a single AS.
   * **Border Gateway Protocol (BGP)** operates at border routers to exchange summarized network reachability *between* different ASes.
3. **CIDR (Classless Inter-Domain Routing) & Route Aggregation (Supernetting)**:
   * Replaced rigid Class A/B/C boundaries with variable prefix lengths (e.g., `/16`, `/20`, `/24`).
   * **Route aggregation** combines many contiguous smaller subnets into **one summarized prefix** (e.g., announcing one `/16` prefix instead of 256 separate `/24` entries), cutting global routing table sizes by orders of magnitude. Routers select the best path using **Longest Prefix Match**.
4. **Default Routes (`0.0.0.0/0` in IPv4 / `::/0` in IPv6)**:
   * Most routers (home, office, enterprise edge) store only local routes plus **one Default Route (`0.0.0.0/0`)** pointing to their upstream ISP gateway. Only core Tier-1 **Default-Free Zone (DFZ)** BGP routers maintain full aggregated prefix tables (~950,000 prefixes instead of billions of hosts).

### 📊 Flowchart
```mermaid
flowchart TD
    Host["Home Laptop"] -->|"Packet to 142.250.190.78"| HomeR["Home Router (Tiny Table: LAN + Default Route 0.0.0.0/0)"]
    HomeR -->|"Uses Default Route -> Upstream"| ISP["Regional ISP AS Border Router (Runs BGP)"]
    ISP -->|"CIDR Aggregated Route (e.g. 142.250.0.0/15)"| Tier1["Tier-1 Backbone DFZ Router (~950k Aggregated Prefixes)"]
    Tier1 -->|"BGP Inter-AS Path"| DestAS["Destination AS (e.g. Google AS15169)"]
    DestAS -->|"Internal IGP (OSPF/IS-IS)"| DestSubnet["Specific Server Subnet -> Target Host"]
```

### 🌟 Real-Life Example
* **The Global Postal System Analogy**: Your neighborhood post office doesn't memorize every house street address in Paris or Tokyo. A letter addressed abroad simply goes to the Central Hub (**Default Route**). International hubs sort strictly by **Country and City Postal Code Prefix** (**CIDR Aggregation + BGP**), and only the final local carrier looks up the exact house number (**Local Subnet + ARP**).

### 🌐 Browser Photos & Diagrams

**Autonomous Systems & BGP routing topology** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:AS-BGP.png))

<img src="https://upload.wikimedia.org/wikipedia/commons/5/5c/AS-BGP.png" alt="Autonomous Systems and BGP routing topology" width="650" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**Real core/service-provider router hardware** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cisco7600seriesrouter.jpg))

<img src="https://upload.wikimedia.org/wikipedia/commons/5/5f/Cisco7600seriesrouter.jpg" alt="Cisco 7600 series core router hardware" width="500" style="border-radius: 6px;" />

---

## Question 7: What is the Task of an Ethernet Switch? Explain in Detail

### 📌 Problem Statement
> **"What is the task of an Ethernet switch? Explain in detail."**  
> *(Source: `TP05.pdf`, Question 7)*

### 📖 Lesson & Course Context (`C03.pdf`)
* **Slide 3**: Hardware devices include routers, **switches**, bridges, hubs, repeaters, and network interfaces.
* **Slide 4**: "**Node** is used to refer to any computer or **switching device** attached to a network."
* **Slide 15 (LANs)**: Larger campus/office LANs are built from many segments interconnected by **switches** or hubs; **Ethernet** is the main technology for wired LANs.
* **Slide 20 (Network Errors)**: Packets can be lost due to **processing delays** and **buffer overflow at the switches** and destination node.

### 💡 Full Explanation
An **Ethernet switch** is a **Layer 2 (Data Link Layer)** device that interconnects LAN segments and hosts, forwarding Ethernet frames selectively using **48-bit hardware MAC addresses**:

1. **Dynamic MAC Address Learning**:
   * The switch maintains a **CAM (Content Addressable Memory) / MAC Address Table** mapping `[MAC Address → Physical Port + VLAN + Aging Timer]`.
   * Whenever a frame arrives on Port $X$, the switch inspects its **Source MAC address** and records that that MAC address lives on Port $X$.
2. **Intelligent Frame Forwarding & Filtering**:
   * The switch looks up the **Destination MAC address** in its CAM table:
     * **Forward (Known Unicast)**: If found on Port $Y$, the switch transmits the frame **only out Port $Y$**, keeping all other ports quiet.
     * **Flood (Unknown Unicast)**: If not yet in the CAM table, the switch floods the frame out **all active ports except Port $X$** so the target responds and gets learned.
     * **Broadcast (`FF:FF:FF:FF:FF:FF`) / Multicast**: Floods out all ports in the broadcast domain/VLAN except the incoming port.
3. **Collision Domain Isolation & Full-Duplex Operation**:
   * Unlike legacy **hubs** (Slide 15) where every port shares one half-duplex collision domain, each switch port is its **own dedicated collision domain** operating in **full-duplex mode** (simultaneous transmit and receive at 1 Gbps / 10 Gbps per port).
4. **Store-and-Forward Buffering & Error Checking**:
   * Switches buffer incoming frames, verify the Ethernet **FCS (CRC checksum)** to drop damaged frames, and queue frames during bursts. As **Slide 20** highlights, severe congestion can cause **buffer overflow at switches**, dropping packets.
5. **Loop Prevention & Logical Segmentation**:
   * Managed switches run **Spanning Tree Protocol (STP)** to block redundant loop paths and support **VLANs** to isolate broadcast domains.

### 📊 Flowchart
```mermaid
flowchart TD
    In["Ethernet Frame arrives on Port X"] --> Learn["1. Learn: Record Source MAC -> Port X in CAM Table"]
    Learn --> CheckCRC{"2. Valid FCS Checksum?"}
    CheckCRC -->|"Corrupt"| Drop["Drop Frame"]
    CheckCRC -->|"Valid"| Lookup{"3. Lookup Destination MAC in CAM Table"}
    Lookup -->|"Broadcast FF:FF:FF:FF:FF:FF or Unknown"| Flood["Flood out ALL ports except Port X"]
    Lookup -->|"Found on Port X itself"| Filter["Filter / Drop (Already on same segment)"]
    Lookup -->|"Found on Port Y"| Forward["Forward ONLY to Port Y (Buffer if Port Y busy)"]
```

### 🌟 Real-Life Example
* **University Computer Lab Switch**: In a lab with 40 PCs and 1 printer connected to a 48-port switch, when PC #3 (Port 3) prints a document to the Printer (Port 45), the switch delivers frames **only between Port 3 and Port 45**. Meanwhile, PC #10 and PC #11 can transfer gigabytes of data simultaneously at full 1 Gbps without any collisions or eavesdropping between unrelated ports.

### 🌐 Browser Photos & Diagrams

**MAC Address Table & ARP diagram** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:MAC_Table.PNG))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/8/8e/MAC_Table.PNG/960px-MAC_Table.PNG" alt="Ethernet switch MAC address table and ARP table diagram" width="700" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**Real photo of Ethernet switches connected with network cables** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Network_switches.jpg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e5/Network_switches.jpg/960px-Network_switches.jpg" alt="Rack-mounted Ethernet switches with patch cables" width="650" style="border-radius: 6px;" />

**Real enterprise switch hardware photo** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Smartswitch6000.jpg))

<img src="https://upload.wikimedia.org/wikipedia/commons/d/d5/Smartswitch6000.jpg" alt="Enterprise SmartSwitch 6000 hardware" width="450" style="border-radius: 6px;" />

---

## Question 8: How Can We Be Sure No Two Computers on the Internet Have the Same IP Address?

### 📌 Problem Statement
> **"How can we be sure that no two computers on the Internet have the same IP addresses?"**  
> *(Source: `TP05.pdf`, Question 8)*

### 📖 Lesson & Course Context (`C03.pdf`)
* **Slides 4 & 19**: The Internet integrates diverse subnets through a common software layer supporting **addressing** and data transmission.
* **Slide 9**: Discusses evolving **addressing** mechanisms to handle Internet growth.

### 💡 Full Explanation
Global IP uniqueness is guaranteed through a **strict top-down hierarchical allocation registry**, combined with **automated local assignment and conflict-detection protocols**:

1. **Global Root Authority — IANA (Internet Assigned Numbers Authority)**:
   * Maintains the master authoritative pool of all IPv4 and IPv6 addresses so no block is issued twice.
2. **5 Regional Internet Registries (RIRs)**:
   * IANA delegates huge non-overlapping IP blocks to 5 geographic RIRs:
     * **APNIC** — Asia-Pacific (covers Cambodia)
     * **ARIN** — North America
     * **RIPE NCC** — Europe, Middle East, Central Asia
     * **LACNIC** — Latin America & Caribbean
     * **AFRINIC** — Africa
3. **National Registries (NIRs) & ISPs**:
   * RIRs allocate smaller non-overlapping CIDR blocks to National Registries and ISPs, which assign unique public IPs/subnets to organizational and home customers.
4. **Local Uniqueness (DHCP + Gratuitous ARP / DAD)**:
   * Inside a LAN, **DHCP** leases unique addresses from a managed pool and tracks lease expirations.
   * Before using an IP (especially if statically configured), hosts run **Gratuitous ARP** (IPv4) or **Duplicate Address Detection — DAD** (IPv6): broadcasting *"Is anyone using this IP?"* If a neighbor replies, the OS rejects the IP as a conflict.
5. **Key Nuances**:
   * **Private IPs (RFC 1918)** *do* repeat across separate homes/companies (`192.168.1.10`), which is safe because **NAT** translates them behind globally unique **public** IPs.
   * **Anycast** (e.g., `8.8.8.8`, `1.1.1.1`) intentionally assigns one public IP to multiple geographically distributed servers, and BGP routes traffic only to the nearest instance.

### 📊 Flowchart
```mermaid
flowchart TD
    IANA["IANA (Global Master IP Registry)"] --> APNIC["APNIC (Asia-Pacific)"]
    IANA --> ARIN["ARIN (North America)"]
    IANA --> RIPE["RIPE NCC (Europe / Middle East)"]
    IANA --> LACNIC["LACNIC (Latin America)"]
    IANA --> AFRINIC["AFRINIC (Africa)"]

    APNIC -->|"Non-overlapping CIDR Block"| ISP["Local ISP (e.g. Cambodian ISP)"]
    ISP -->|"Unique Public IP"| CustRouter["Customer Gateway Router"]
    CustRouter -->|"DHCP Lease + Gratuitous ARP / DAD Check"| Hosts["Unique Local Private IPs (No LAN Conflict)"]
```

### 🌟 Real-Life Example
* **International Phone Number Allocation**: Just as the ITU assigns country codes (`+855` for Cambodia) → national regulators assign carrier prefixes (`012`, `010`) → telecoms assign unique customer numbers, **IANA** allocates blocks to **APNIC**, APNIC allocates blocks to Cambodian ISPs, and the ISP assigns a unique public IP to your router; locally, **DHCP + Gratuitous ARP** guarantees your phone and laptop never claim the same LAN IP.

### 🌐 Browser Photos & Diagrams

**World map of the 5 Regional Internet Registries (RIRs)** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Regional_Internet_Registries_world_map.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/9/95/Regional_Internet_Registries_world_map.svg/960px-Regional_Internet_Registries_world_map.svg.png" alt="Regional Internet Registries world map" width="700" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

---

## Question 9: Best Technique to Calculate Message Transmission Time and Procedure

### 📌 Problem Statement
> **"What is the best technique to calculate message transmission time? Explain the procedure."**  
> *(Source: `TP05.pdf`, Question 9)*

### 📖 Lesson & Course Context (`C03.pdf`, Slides 6–8, 16, 21)
* **Slide 6** explicitly gives the core formula:
  $$\text{Message transmission time} = \text{latency} + \left(\frac{\text{length}}{\text{data transfer rate}}\right)$$
* **Slide 6** defines both terms:
  * **Latency ($L$)**: *"the delay that occurs after a send operation is executed and before data starts to arrive at the destination computer. It is the time required to transfer an empty message."* Determined by **software overheads**, **routing delays**, and **load-dependent statistical elements** (queuing/channel access).
  * **Data transfer rate ($R$)**: *"the speed at which data can be transferred between 2 computers in the network"*, determined by **physical characteristics**.
* **Slides 7–8 & 21**: For small messages, latency dominates; WAN latencies (`100–500 ms` on Slide 21) are much higher than LAN latencies (`1–10 ms`).

### 💡 Full Explanation & Step-by-Step Procedure
The best technique combines the **Slide 6 analytical equation** with **active empirical network measurement** (`ping` + `iperf3`) and **protocol overhead calculation**:

1. **Step 1 — Determine Total Message Length in Bits ($S_{\text{total}}$)**
   * Convert payload bytes to bits ($\times 8$).
   * For real-world accuracy, account for **MTU packetization and protocol headers** (Ethernet MTU = `1500 bytes`; IPv4 header = `20 bytes`, TCP header = `20 bytes`, leaving `1460 bytes` payload per packet, plus `14–18 bytes` L2 Ethernet framing):
     $$N_{\text{packets}} = \left\lceil \frac{S_{\text{bytes}}}{\text{MTU} - \text{Headers}} \right\rceil$$
     $$S_{\text{total}} = \left(S_{\text{bytes}} + N_{\text{packets}} \times \text{Total Header Bytes}\right) \times 8 \text{ bits}$$

2. **Step 2 — Measure or Estimate One-Way Latency ($L$)**
   * Send a minimal/empty probe (`ping` or empty TCP handshake) over multiple trials to capture Round-Trip Time ($RTT$):
     $$L \approx \frac{RTT}{2} + \text{OS Protocol Stack Software Overhead}$$
   * *(In theoretical calculations, use given latency or Slide 21 benchmarks: LAN $1\text{–}10\text{ ms}$, WAN $100\text{–}500\text{ ms}$.)*

3. **Step 3 — Measure Effective Data Transfer Rate ($R$)**
   * Run **`iperf3`** between sender and receiver to measure the actual bottleneck throughput $R$ in **bits/second** under current network load ($1\text{ Mbps} = 10^6\text{ bps}$, $1\text{ Gbps} = 10^9\text{ bps}$).

4. **Step 4 — Compute Total Transmission Time ($T$)**
   $$T = L + \frac{S_{\text{total}}}{R}$$
   * *(For new TCP connections, add $1 \times RTT$ for the 3-way handshake.)*

#### Quick Worked Calculation
Over a WAN with $L = 100\text{ ms} = 0.1\text{ s}$ and $R = 10\text{ Mbps} = 10^7\text{ bps}$:
* **Small RPC message (500 bytes = 4,000 bits)**:
  $$T = 0.1\text{ s} + \frac{4,000}{10^7}\text{ s} = 0.1004\text{ s} \approx 100.4\text{ ms}$$
  *(99.6% of total time is **latency**.)*
* **Large 10 MB file ($80 \times 10^6$ bits)**:
  $$T = 0.1\text{ s} + \frac{80 \times 10^6}{10^7}\text{ s} = 8.1\text{ seconds}$$
  *(98.8% of total time is **data transfer rate**.)*

### 📊 Flowchart
```mermaid
flowchart LR
    S1["Step 1: Compute Total Bits S (Payload + MTU Headers x 8)"] --> S2["Step 2: Measure Latency L (ping RTT/2 + OS Overhead)"]
    S2 --> S3["Step 3: Measure Bottleneck Transfer Rate R (iperf3 in bps)"]
    S3 --> S4["Step 4: Calculate T = L + S/R"]

    subgraph Timeline["What Happens Over Time T"]
        direction LR
        Start["send called"] -->|"Latency L (Empty msg delay: OS + Propagation + Router Queue)"| FirstBit["First Bit Arrives"]
        FirstBit -->|"Transfer Time S/R (Serialization + Physical Bit Rate)"| LastBit["Last Bit Arrives"]
    end
```

### 🌟 Real-Life Example
* **WhatsApp Message vs. 100 MB Video Upload (Phnom Penh → Singapore)**:
  * A 500-byte text message takes microseconds to serialize onto fiber/4G, so almost all waiting time (~50–100 ms) comes from **latency**.
  * A 100 MB ($800\text{ Mb}$) project video over a `20 Mbps` uplink takes $0.05\text{ s} + \frac{800\text{ Mb}}{20\text{ Mbps}} = 40.05\text{ seconds}$—dominated by **transfer rate**.

### 🌐 Browser Photos & Diagrams

**Breakdown of transmission, propagation, queuing, and processing delays** ([Wikipedia — Network delay](https://en.wikipedia.org/wiki/Network_delay) / [File page](https://en.wikipedia.org/wiki/File:Graphical_Description_of_Network_Delay.png))

<img src="https://upload.wikimedia.org/wikipedia/en/3/32/Graphical_Description_of_Network_Delay.png" alt="Graphical description of network delay (processing, queuing, transmission, propagation)" width="520" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**Signal-level propagation delay timing diagram** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Propagation_delay_timing_diagram.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/7/73/Propagation_delay_timing_diagram.svg/960px-Propagation_delay_timing_diagram.svg.png" alt="Signal propagation delay timing diagram" width="420" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

---

## Question 10: Main Types of Internet Security Threats

### 📌 Problem Statement
> **"Describe possible occurrences of each of the main types of security threat (threats to processes, threats to communication channels, denial of service) that might occur on the Internet."**  
> *(Source: `TP05.pdf`, Question 10)*

### 📖 Lesson & Course Context (`C03.pdf` & `C02.pdf`)
* **`C02.pdf` Slides 4–5**: The Security Model classifies threats into **threats to processes**, **threats to communication channels**, and **denial of service attacks** (plus attacks on data integrity and secrecy).
* **`C03.pdf` Slides 10–11, 22–26**: Explains defense via **firewalls** (service/behavior/user control, filtering spam), **bastion hosts / DMZ**, **cryptography**, and **VPNs**.

### 💡 Full Explanation & Possible Internet Occurrences

#### 1. Threats to Processes (Targeting Client or Server Programs)
* **Masquerading / Spoofing & Phishing**: An attacker creates a fake service (e.g., `paypa1-login.com`) or spoofs sender headers/tokens to impersonate a legitimate server or user.
* **Code Injection & Remote Code Execution (RCE)**: Exploiting unvalidated input or memory bugs—such as **SQL Injection**, **Buffer Overflows**, or **Log4Shell**—to force a server process to execute attacker code or leak databases.
* **Trojan Horses & Malicious Mobile Code**: Malicious scripts or executables disguising themselves as legitimate software to steal local files, credentials, or SSH keys.

#### 2. Threats to Communication Channels (Targeting Messages in Transit)
* **Eavesdropping / Packet Sniffing (Confidentiality Loss)**: Capturing unencrypted traffic (HTTP, Telnet, FTP) on public Wi-Fi or compromised routers to steal passwords, cookies, and personal data.
* **Message Tampering / Man-in-the-Middle (MITM) (Integrity Loss)**: Intercepting and modifying packets in flight (e.g., altering bank transfer recipients/amounts or injecting malicious scripts into HTTP downloads).
* **Replay Attacks**: Capturing a valid request packet (even encrypted) and re-transmitting it repeatedly to duplicate actions (e.g., repeating a payment request if sequence numbers/nonces aren't enforced).

#### 3. Denial of Service — DoS / DDoS (Targeting Availability)
* **TCP SYN Flooding**: Flooding a server with spoofed `SYN` connection requests without finishing the 3-way handshake, exhausting the server's connection queue so real users are blocked.
* **Volumetric DDoS / Amplification Attacks**: Using a botnet to send small spoofed UDP queries to open **DNS** or **NTP** servers, reflecting massive amplified traffic (hundreds of Gbps) onto the victim's link.
* **Application-Layer Floods (HTTP Floods)**: Botnets sending thousands of expensive requests per second (e.g., `/search` or `/login`) to exhaust CPU and database connections.

### 📊 Flowchart
```mermaid
flowchart TD
    Attacker["Internet Attacker / Botnet"] --> T1["1. Threats to Processes"]
    Attacker --> T2["2. Threats to Communication Channels"]
    Attacker --> T3["3. Denial of Service (DoS / DDoS)"]

    T1 --> T1a["Masquerading / Fake Server"]
    T1 --> T1b["SQL Injection / RCE / Malware"]

    T2 --> T2a["Eavesdropping / Sniffing (Plaintext)"]
    T2 --> T2b["Message Tampering / MITM"]
    T2 --> T2c["Replay Attack"]

    T3 --> T3a["TCP SYN Flood (Connection Exhaustion)"]
    T3 --> T3b["DNS/NTP Amplification (Link Saturation)"]
    T3 --> T3c["HTTP Request Flood (CPU/DB Exhaustion)"]

    T1a & T1b -.->|"Mitigated by"| D1["Firewall Service/Behavior Control + Auth + Patching"]
    T2a & T2b & T2c -.->|"Mitigated by"| D2["TLS / IPsec VPN (Encryption + HMAC + Nonces)"]
    T3a & T3b & T3c -.->|"Mitigated by"| D3["Rate Limiting + SYN Cookies + Reverse Proxy / Scrubbing"]
```

### 🌟 Real-Life Examples
1. **Threats to Processes**: The **2021 Log4Shell (CVE-2021-44228)** RCE vulnerability, where crafted HTTP headers caused Java servers to execute remote attacker code; or phishing sites masquerading as university/bank portals.
2. **Threats to Communication Channels**: Attackers sniffing unencrypted HTTP cookies on open coffee shop/airport Wi-Fi, or tampering with unencrypted HTTP downloads.
3. **Denial of Service (DoS / DDoS)**: The **2016 Mirai Botnet attack on Dyn DNS**, where hijacked IoT cameras flooded Dyn's DNS servers and temporarily knocked major services (Twitter, Netflix, GitHub) offline.

### 🌐 Browser Photos & Diagrams

**Man-in-the-Middle attack diagram (communication channel threat)** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Man_in_the_middle_attack.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e7/Man_in_the_middle_attack.svg/960px-Man_in_the_middle_attack.svg.png" alt="Man-in-the-Middle attack diagram" width="650" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**TCP SYN Flood diagram (Denial of Service — protocol resource exhaustion)** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Tcp_synflood.png))

<img src="https://upload.wikimedia.org/wikipedia/commons/9/94/Tcp_synflood.png" alt="TCP SYN Flood attack diagram" width="520" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**Distributed Denial of Service (DDoS) architecture diagram** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Stachledraht_DDos_Attack.svg))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3f/Stachledraht_DDos_Attack.svg/960px-Stachledraht_DDos_Attack.svg.png" alt="DDoS Stacheldraht botnet attack diagram" width="450" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

**DDoS traffic overload schematic** ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ddos-attack-ex.png))

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/9/93/Ddos-attack-ex.png/960px-Ddos-attack-ex.png" alt="DDoS traffic overload schematic" width="650" style="background-color: #ffffff; padding: 8px; border-radius: 6px;" />

---

## 📊 Quick Exam Revision Summary Table

| Question | Core Concept | Key Memory Point |
| :---: | :--- | :--- |
| **Q1: Gateway** | Network / Security / Protocol Bridge | Connects distinct networks; firewalls & bastion application proxies run on gateways (`C03.pdf` Slides 11, 19, 22, 24). |
| **Q2: 5 Crypto Techniques** | Confidentiality, Integrity, Auth, PKI | **Symmetric** (AES), **Asymmetric** (RSA/ECC), **Hash** (SHA-256), **Digital Signature**, **Digital Certificate (CA)**. |
| **Q3: Public vs Private IP** | Global vs Local Scope + NAT | Public = globally routable & unique; Private (`10/8`, `172.16/12`, `192.168/16`) = reusable locally, needs **NAT**. |
| **Q4: Telnet vs SSH** | Plaintext vs Encrypted Terminal | Telnet = Port 23 plaintext; SSH = Port 22 encrypted + host/key auth + HMAC + SFTP/tunnels. |
| **Q5: VPNs** | Encrypted IP-Level Tunnel | Extends firewall boundary over public Internet via encapsulation & IPsec/TLS (`C03.pdf` Slide 26). |
| **Q6: Routing Scalability** | Hierarchical Routing | Subnet prefixes + **Autonomous Systems** (IGP inside, **BGP** between) + **CIDR aggregation** + **Default routes**. |
| **Q7: Ethernet Switch** | Layer 2 Selective Forwarding | Learns Source MAC into **CAM table**, forwards known unicast to 1 port, isolates collision domains, full-duplex. |
| **Q8: IP Uniqueness** | Hierarchical Allocation + Conflict Check | **IANA → 5 RIRs (APNIC, etc.) → ISPs → Customers**; locally enforced by **DHCP + Gratuitous ARP / DAD**. |
| **Q9: Transmission Time** | $T = L + \frac{S}{R}$ | Measure $L$ (`ping` RTT/2), measure $R$ (`iperf3`), include MTU headers in $S$; latency dominates small msgs (`C03.pdf` Slides 6–7). |
| **Q10: Security Threats** | Processes, Channels, DoS | **Processes** (spoofing, SQLi/RCE), **Channels** (sniffing, MITM, replay), **DoS/DDoS** (SYN flood, DNS amplification). |

# network-security-slides.pdf

> Raw text extracted from `network-security-slides.pdf` (72 pages). Images/diagrams are not included; if a slide looks empty it was mostly a picture.


## Slide 1

```text
Network (in)security

Hacked from the original slides by
Søren Debois and Marco Carbone
```

## Slide 2

```text
Review


         2
```

## Slide 3

```text
                                         Photo by Michael Petrila on Unsplash



You must provide   Otherwise, we’ll just keep doing it wrong.
      feedback.
```

## Slide 4

```text
Review

•        About this course

•        Security models, assumptions, goals
         Con dentiality, Integrity, Availability

•        Security principles




                                                   4
    fi
```

## Slide 5

```text
Security goals

•        Con dentiality
         “Prevent unauthorised access to information.”

•        Integrity
         “Prevent unauthorised altering of information.”

•        Availability
         “Ensure the availability of the system for authorised
         uses.”
    fi
```

## Slide 6

```text
Simplicity        Open design        Compartment.    Min. exposure




Least privilege   Failsafe default   Compl. mediate No single failure
```

## Slide 7

```text
Introduction


               7
```

## Slide 8

```text
Plan
 •    Foundations of Networking

 •    Attacks on the network stack

 •    Denial of service attacks

           Application            HTTP, DNS, SMTP, FTP,
            Transport                    TCP, UDP
             Network                     IP, ICMP
ARP                                                          DHCP
             Data link            802.11, 802.3, Bluetooth
             Physical             802.11, 802.3, Bluetooth
```

## Slide 9

```text
Foundations of Networking
```

## Slide 10

```text
       World Wide Web

An information system on the Internet which allows
documents to be connected to other documents by
hypertext links, enabling the user to search for
information by moving from one document to
another.

     from Wikipedia
```

## Slide 11

```text
            World Wide Web                                                            1989->

                  Open, extensible standards
                  (URL, HTTP, HTML, XML, ..)
         URL Example: http://servername[:port][/pathName][?query][#fragment]
                      http://www.w3.org/Protocols/rfc2616/rfc2616.html
                  HTTP Request (including Command & MIME Types)


       Browser                                               Web
       (client)                                             Server

                                                                       <!DOCTYPE HTML PUBLIC "-//

                    HTTP Reply (status code + perhaps content)
                                                                       W3C//DTD HTML 3.2//EN">
                                                                       <html>
                                                                         <head>
                                                                           <title>Welcome!</title>
                                                                         </head>


            What can the resource be ?
                                                                         <body>
                                                                           <h1>Hello World!</h1>
                                                                           <p> This is a webpage.
                                                                         </body>



•a static le (possibly linking to resources)                           </html>




•a program, dynamically generating a le
•a static/dynamically generated le containing code
  fi
                                                     fi
                                                                  fi
```

## Slide 12

```text
Example

           World Wide Web                                                            1989->


Open, extensible standards (URL, HTTP, HTML, XML, ..)

             URL Example: http://servername[:port][/pathName][?query][#fragment]
                 HTTP Request (including Command & MIME Types)

                                                           Web
      Browser                                                Web       Servlet
                                                          Server
      (client)                                                Server


                   HTTP Reply (status code + perhaps content)           XML
                                                                         file
  •

                                                                                         Service



                                                                                         Server

                                                     Client                 Client      Web
                                                                                        server

 • How it is transferred over                                           Proxy
                                                                        server           Server



 the network                                         Client
                                                                            Client      Web
                                                                                        server
                                                                                          Server
```

## Slide 13

```text
            Terminology (i)
•   Processes run on hosts.

•   Processes send and receive messages on
    communication channels.

•   Processes and communication channels are both
    subject to failures.

•   Channel failures may yield dropped, lost, re-
    ordered or duplicated messages.
```

## Slide 14

```text
              Basic model

process p                                                   process q

       send m                                                        receive



                                  Communication channel
            Outgoing message buffer                       Incoming message buffer
```

## Slide 15

```text
Basic model: Failures

   process p                                                   process q

          send m                                                        receive



                                     Communication channel
               Outgoing message buffer                       Incoming message buffer




Channel may exhibit omission & byzantine failures
```

## Slide 16

```text
Channel failure handling

•   Checksums
    (vs. message corruption)

•   Acknowledgments, timeouts, re-transmissions
    (vs. lost messages)

•   Sequence numbers
    (vs. duplicated/re-ordered messages)
```

## Slide 17

```text
       Fundamental Models
                               Copy of m
    process p                                                         process q

            send m                          The enemy                         receive
                                                              m’
       Process p                m                                           Process q
                                      Communication
                                       Communicationchannel channel
                Outgoing message buffer                            Incoming message buffer



•   Interaction model. Performance (Latency, bandwidth, jitter).

•   Failures.

•   Security. Identi cation, authentication, con dentiality,
    integrity, denial of service
                 fi
                                                       fi
```

## Slide 18

```text
Adversary capabilities (Dolev-Yao model)

•   The adversary has complete control of the network. He
    may:

    •   intercept messages

    •   replay messages

    •   transform message

    •   insert messages

    •   delete messages
```

## Slide 19

```text
Adversary incapabilities

•   The adversary cannot guess our secrets.
```

## Slide 20

```text
               Protocol layers
                    Message sent               Message received
Layers
Application
Presentation

Session
Transport
Network
Data link
Physical
               Sender              Communication             Recipient
                                      medium
```

## Slide 21

```text
 Protocol layers headers
                    Message sent                Message received
Layers
Application
Presentation
Session
Transport
Network
Data link
Physical
               Sender               Communication             Recipient                             Application-layer message
                                       medium



                                                                              Presentation header


                                                             Session header


                                   Transport header


            Network header
```

## Slide 22

```text
Physical layer
```

## Slide 23

_(no extractable text)_

## Slide 24

_(no extractable text)_

## Slide 25

```text
The physical layer

•   Responsibility:
    Transmission of binary data across a physical link

•   Usually broadcast
    (e.g., IEEE 802.3 Ethernet)

•   Interconnection via hub

•   Usually provides no guarantees.
```

## Slide 26

```text
The physical layer

•   Responsibility:
    Transmission of binary data across a physical link

•   Usually broadcast
    (e.g., IEEE 802.3 Ethernet)

•   Usually provides no guarantees




         Let’s break it!
```

## Slide 27

```text
Adversary capabilities (Dolev-Yao model)

•   The adversary has complete control of the network. He
    may:

    •   intercept messages

    •   replay messages

    •   transform message

    •   insert messages

    •   delete messages
```

## Slide 28

```text
Attacks on the physical layer

•   Eavesdropping (con dentiality)
    Frames are broadcast;
    I can see them even if they aren’t for me.

•   Tampering (integrity)
    You won’t detect my change

•   Denial-of-service (availability)
    If I put enough noise on the line, you won’t send or receive any
    messages.

•   Message injection
    I can put arbitrary messages on the wire
                    fi
```

## Slide 29

```text
Data-link layer
```

## Slide 30

```text
The data-link layer

•   Responsibility:
    Transmission of packets between hosts connected by a
    physical link

•   Solves addressing:
    Media Access Control (MAC) addresses

•   Solves (partly) reliability:
    Checksums (e.g., IEEE 802.3 use of CRC)

•   Performance gains by using switches rather than hubs
```

## Slide 31

```text
   802.3: Ethernet (frame)
  length 0             2              4       6        …      1500    -   MAC destination, source:
 byte
   0                                      Preamble                        “To”, “From”
                                                                          (May be broadcast)
   7      SFD
   8                       MAC destination                            -   Payload (actual contents) up
                                                                          to 1500 bytes
  14                           MAC source
  20         802.1Q (0-4)(optional)                                   -   Frame Check Sequence:
 20–24                                            Payload (42-1500)       32-bit Cyclic Redundancy
                                                                          Check checksum
66–1524                      FCS                                          Detects error bursts < 32 bit
70–1528                           Interpacket gap (12)
                                                                      -   Check failed => Frame
                                                                          dropped
                                                                                                          31
```

## Slide 32

```text
   802.3: Ethernet (frame)
  length 0             2              4       6        …      1500    -   MAC destination, source:
 byte
   0                                      Preamble                        “To”, “From”
                                                                          (May be broadcast)
   7      SFD
   8                       MAC destination                            -   Payload (actual contents) up
                                                                          to 1500 bytes
  14                           MAC source
  20         802.1Q (0-4)(optional)                                   -   Frame Check Sequence:
 20–24                                            Payload (42-1500)       32-bit Cyclic Redundancy
                                                                          Check checksum



                 Let’s break it!
66–1524                      FCS                                          Detects error bursts < 32 bit
70–1528                           Interpacket gap (12)
                                                                      -   Check failed => Frame
                                                                          dropped
                                                                                                          32
```

## Slide 33

```text
Attacks on the data link layer

•   Tampering (integrity)
    CRC is cryptographically weak;
    you won’t detect my change
    (We’ll do this in the Crypto-lecture.)

•   Message injection/MAC spoo ng
    I can put arbitrary messages on the wire

•   Eavesdropping (con dentiality)
    Frames are broadcast;
    I can see them even if they aren’t for me.
    Switches: MAC ooding
               fl
                     fi
                                 fi
```

## Slide 34

```text
MAC ooding

•   Transmit enough fake frames with new src addresses that
    the switches’ table contains no actual addresses

•   Switch must now broadcast all frames
     fl
```

## Slide 35

```text
ff:78:ad:00:fe:01                                                          01:00:5e:00:00:fb




                                 Link 1       Link 2



                                          Link 3
                    00:21:f7:c2:aa:00
                                                       MAC                     Link

                                                       ff:78:ad:00:fe:01                   1

                                                       01:00:5e:00:00:fb                   2
```

## Slide 36

```text
Network layer
```

## Slide 37

```text
Network layer

•   IP protocol
    (IPv4)

•   Hosts identi ed by IP addresses

•   Best-effort (unreliable) delivery

•   May introduce packet duplication, out-of-order delivery
           fi
```

## Slide 38

```text
IP Operations

•   Next-hop routing

•   BGP, ARP, DHCP

•   MTU (v4 only), Fragmentation
```

## Slide 39

```text
     IPv4 Header



   bit 0   1   2   3   4   5   6   7   8   9   10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31
byte
 0        Version          IHL                 DSCP        ECN                   Total Length
 4                         Identi cation                         Flags             Fragment Offset
 8          Time To Live                       Protocol                      Header Checksum
12                                                    Source IP Address
16                                                 Destination IP Address
20                                                    Options (if IHL > 5)
     fi
```

## Slide 40

```text
IP Operations

•   Next-hop routing

•   BGP, ARP, DHCP

•   MTU (v4 only), Fragmentation




         Let’s break it!
```

## Slide 41

```text
IP Operations

•        Next-hop routing

•        BGP, ARP, DHCP

•        MTU (v4 only), Fragmentation




             Let’s break it!
                                              Con denti
                                                 ality
                            Let’s break it!    Integrity
                                              Availability
    fi
```

## Slide 42

```text
Spoo ng

•   ARP Cache Poisoning (?)
    (aka ARP spoo ng, ARP Poison Routing)
    Spoof ARP “is” packets redirecting traf c for other IP to
    my machine.

•   IP Spoo ng


•   DHCP Starvation
    fi
         fi
              fi
                                      fi
```

## Slide 43

```text
IP Spoo ng
    fi
```

## Slide 44

```text
Local denial-of-service attacks

•   ARP Cache poisoning

•   DHCP Starvation
```

## Slide 45

```text
Remote denial-of-service attacks

•        Ping ooding

•        IP fragmentation attack

•        Distribute the attack from many attacking machines for
         maximum effect
    fl
```

## Slide 46

```text
Transport layer
```

## Slide 47

```text
TCP

•   Connection-oriented, reliable, streaming protocol.

•   Achieved by message/acknowledgment sequence
    numbers, timeouts.

•   Protocol speci ed as a fairly complex state machine

•   Also: Flow control, congestion control
            fi
```

## Slide 48

```text
Connection setup
•   3-way handshake

•   A TCP connection is identi ed
    by all of (ip1, port1, ip2, port2).

•   … so, a web-server at
    130.226.133.47:80 can have
    multiple connections at that
    single port.
                          fi
```

## Slide 49

```text
   bit    0   1   2   3    4   5   6          7       8       9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31
byte
     0 Source port                                                                     Destination port

     4 Sequence number

     8 Acknowledgment number (on ACK)

                                          N       C       E    U   A   P   R   S   F
    12 Data offset        Reserved        S       W       C    R   C   S   S   Y   I   Window size
                                                  R       E    G   K   H   T   N   N

    16 Checksum                                                                        Urgent pointer (on URG)

    20
         Options …
…




         URG out-of-band receive                                                       SYN synchronise sequence number

         ACK acknowledgment signi cant                                                 RST drop connection

         PSH do not buffer                                                             FIN last packet
                                     fi
```

## Slide 50

```text
   bit    0   1   2   3    4   5   6          7       8       9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31
byte
     0 Source port                                                                     Destination port

     4 Sequence number

     8 Acknowledgment number (on ACK)

                                          N       C       E    U   A   P   R   S   F
    12 Data offset        Reserved        S       W       C    R   C   S   S   Y   I   Window size
                                                  R       E    G   K   H   T   N   N

    16 Checksum                                                                        Urgent pointer (on URG)

    20
         Options …
…




         URG out-of-band receive                                                       SYN synchronise sequence number




                      Let’s break it!
         ACK acknowledgment signi cant                                                 RST drop connection

         PSH do not buffer                                                             FIN last packet
                                     fi
```

## Slide 51

```text
TCP sequence prediction attack

•   Suppose we want to hi-jack a connection from host A to
    B.

•   TCP Sequence numbers are sent in cleartext
    (eavesdropping)

•   Listen to traf c from B. Kill B’s end of the connection
    (e.g., next slide)

•   Spoof TCP packets to A.
           fi
```

## Slide 52

```text
TCP RESET attack

•   Spoof TCP packet with RST set to 1.

•   Remote system should drop connection

•   Bypassing IDS/Firewall may require sequence prediction.
```

## Slide 53

```text
TCP SYN ood
•   Send large volumes of initial
    SYN message

•   Very cheap

•   Ties up bu ers at receiving end
        ff
             fl
```

## Slide 54

```text
Application layer
```

## Slide 55

```text
Domain names

•   How do I nd the IP address for www.itu.dk?

•   Using a UDP query to the Domain-name system

•   Premise: You must know some nameserver
       fi
```

## Slide 56

```text
All layers
```

## Slide 57

```text
All broken




      Application   HTTP, DNS, SMTP, FTP,
       Transport           TCP, UDP
       Network             IP, ICMP
       Data link    802.11, 802.3, Bluetooth
       Physical     802.11, 802.3, Bluetooth
```

## Slide 58

```text
Denial of Service


                    58
```

## Slide 59

```text
“What happens if this botnet actually takes
 down google.com and we lose all of our
              revenue?”

                  – Google
```

## Slide 60

```text
Consume the resources of your computer

•   Network bandwidth

•   System resources

•   Application resources
```

## Slide 61

```text
                                       ~ $ time ping dcr.itu.dk
                                       PING tiger.itu.dk (130.226.142.220): 56 data bytes
                                       64 bytes from 130.226.142.220: icmp_seq=0 ttl=60 time=1.026 ms
                                       64 bytes from 130.226.142.220: icmp_seq=1 ttl=60 time=0.540 ms
                                       64 bytes from 130.226.142.220: icmp_seq=2 ttl=60 time=0.697 ms
                                       64 bytes from 130.226.142.220: icmp_seq=3 ttl=60 time=0.778 ms
                                       64 bytes from 130.226.142.220: icmp_seq=4 ttl=60 time=0.611 ms
                                       ^C
                                       --- tiger.itu.dk ping statistics ---
                                       5 packets transmitted, 5 packets received, 0.0% packet loss
                                       round-trip min/avg/max/stddev = 0.540/0.730/1.026/0.168 ms


Ping ood                               real
                                       user
                                               0m4.353s
                                               0m0.001s
                                       sys 0m0.003s
                                       ~ $ time sudo ping -f -s 65507 dcr.itu.dk
                                       PING tiger.itu.dk (130.226.142.220): 65507 data bytes
Send                                   ..Request timeout for icmp_seq 525
                                       ..Request timeout for icmp_seq 792
- max-size ping (-s 65507)             ..Request timeout for icmp_seq 872
                                       .^C
- at max rate (-f)                     --- tiger.itu.dk ping statistics ---
                                       1368 packets transmitted, 1364 packets received, 0.3% packet loss
                                       round-trip min/avg/max/stddev = 3.401/3.843/10.840/0.475 ms

To overwhelm receiver.                 real    0m4.681s
                                       user    0m0.048s
                                       sys 0m0.180s
Example on the right:                  ~ $

target not particularly overwhelmed.
   fl
```

## Slide 62

```text
     Source address spoo ng

     •        Ping packets are returned to sender.
              The adversary wouldn’t want that.
   bit 0       1    2   3   4   5   6   7   8   9   10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31
byte

 0            Version           IHL                 DSCP          ECN                  Total Length
 4                          Identi cation (IP ID)                       Flags            Fragment Offset
 8                 Time To Live                     Protocol                         Header Checksum
12                                                            Source IP Address
16                                                          Destination IP Address
20   •                                                       Options (if IHL > 5)




                                                                                                                    62
         fi
                                                       fi
```

## Slide 63

```text
UDP ood

•   Same idea as ping ood, but UDP

•   Targets speci c port

•   Target returns UDP-reply or ICMP message

•   Consumes both bandwidth and local resources
    fl
           fi
                 fl
```

## Slide 64

```text
SYN spoo ng
Leave the the 3-way handshake
hanging.

Consumes bu ers on the server
side.

Very cheap.
         ff
              fi
```

## Slide 65

```text
Distributed Denial of Service attacks

•   Hack a lot of other devices (zombies)

•   Instruct them all (botnet) to DDoS your actual target

•   Arrange zombies in a hierarchy. IRC popular for
    command-and-control (C&C).
```

## Slide 66

```text
Ampli cation attacks

•   Generate more than one reply for each spoofed request

•   DNS request “any” : 30 bytes

•   DNS response to “any”: 150 bytes

•   Ampli cation factor: 50x
    fi
         fi
```

## Slide 67

```text
Ampli cation attacks




                  source: f5.com
  fi
```

## Slide 68

```text
In the real world

•   2002: 400 Mbps

•   2010: 100 Gbps

•   2013: 300 Gbps (Spamhaus)

•   2015: 600 Gbps (BBC)

•   2018: 1350 Gbps (github)
```

## Slide 69

```text
Defenses

•   Cannot be prevented completely:
    Legitimate traf c; The Slashdot effect.

•   DNS Re ection:
    Firewall may block replies to requests I didn’t send

•   Ampli cation via IP broadcast:
    Firewall blocks broadcasts from outside local network
    fi
         fl
              fi
```

## Slide 70

```text
Defenses (II)

•   RFC 2827. Block IP-spoo ng at earliest point—local ISP
    knows if originator IP is legit or not.

•   SYN-cookies vs. SYN-spoo ng: encode all necessary
    state in SYN-ACK sequence number(!)

•   Vs. Application-resources: CAPTCHAs.
                       fi
                            fi
```

## Slide 71

```text
Summary


          71
```

## Slide 72

```text
Summary

•   Attacks on the network stack

•   Denial of service attacks
```

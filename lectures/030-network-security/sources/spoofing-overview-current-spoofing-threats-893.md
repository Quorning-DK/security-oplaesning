# spoofing-overview-current-spoofing-threats_893.pdf

> Raw text extracted from `spoofing-overview-current-spoofing-threats_893.pdf` (6 pages). Images/diagrams are not included; if a page looks empty it was mostly a picture.


## Page 1

```text
Global Information Assurance Certification Paper



                           Copyright SANS Institute
                           Author Retains Full Rights
  This paper is taken from the GIAC directory of certified professionals. Reposting is not permited without express written permission.




Interested in learning more?
Check out the list of upcoming events offering
"Security Essentials: Network, Endpoint, and Cloud (Security 401)"
at http://www.giac.org/registration/gsec
```

## Page 2

```text
               Neil B. Riser
               Spoofing: An Overview of Some the Current Spoofing Threats
               July 1, 2001
               Version 1.2d




                                                                                       s.
                                                                                    ht
               Introduction




                                                                                rig
               Spoofing can take on many forms in the computer world, all of which involve
               some type fraudulent representation of information. There are a variety of




                                                                            ull
               methods and types of spoofing. I would like to introduce and explain four in this




                                                                           f
               paper:




                                                                       ins
               Key fingerprint = AF19 FA27 2F94 998D FDB5 DE3D F8B5 06E4 A169 4E46
                                  • IP




                                                                    eta
                                  • ARP
                                  • Web




                                                                 rr
                                  • DNS



                                                              ho
                                                            ut
               There are no legal or constructive uses for implementing spoofing of any type.
               Some of the outcomes might be sport, theft, vindication or some other malicious
                                                          A
               goal. The gravity of these attacks can be very severe, can cost us millions of
                                                       5,

               dollars and should not be overlooked by the Internet security community.
                                                     00
                                                  -2



               IP Spoofing
                                               00




               IP spoofing is used to gain unauthorized access to a computer. The attacker
               forwards packets to a computer with a source address indicating that the packet
                                            20




               is coming from a trusted port or system. Attackers must go through some
                                         te




               complicated steps to accomplish the task. They must:
                                       tu




                   •   Acquire a target
                                    sti




                   •   Acquire an IP address of a trusted machine
                                  In




                   •   Disable communication of the trusted machine (e.g. syn flooding)
                   •   Sample a communication between the target and trusted hosts
                               NS




                   •   Guess the sequence numbers of the trusted machine
                           SA




                   •   Modify the packet headers so that it appears that the packets are coming
                       from the trusted host
                        ©




                   •   Attempt connection to an address authenticated service or port.
                   •   If successful, the attacker will plant some kind of backdoor access for
                       future reference (http://www.fc.net/phrack/files/p48/p48-14.html; 6/4/01.

               System
               Key       A impersonates
                    fingerprint = AF19 FA27system  B byFDB5
                                            2F94 998D   sending
                                                            DE3DB's  address
                                                                  F8B5       instead
                                                                        06E4 A169    of its own.
                                                                                  4E46
               The reason for doing this is that systems tend to function within groups of other
               ``trusted'' systems. This trust is implemented in a one-to-one fashion; system A
               trusts system B. IP spoofing occurs in the following manner: if system A trusts
               system B and system C spoofs system B, then system C can gain otherwise



© SANS Institute 2000 - 2005                                                          Author retains full rights.
```

## Page 3

```text
               denied access to system A. This is all made possible by means of IP address
               authentication, and if the packets are coming from external sources- poorly
               configured routers.




                                                                                       s.
                                                                                    ht
                                                                                rig
                  A trusts B          trust




                                                                           full
                                                                       ins
               Key fingerprint = AF19 FA27C2F94
                                            spoofs as FDB5
                                                998D  B    DE3D F8B5 06E4 A169 4E46




                                                                   eta
                                                                rr
               One of the major drawbacks with IP spoofing is that C never “sees” the
               responses from A. This is completely blind attack, much experience and



                                                              ho
               knowledge of what to expect from the target’s responses is needed to
               successfully carry out his attack.         Aut
               Some of the most common ways to avoid this type of attack are to disable
                                                       5,

               source-routed packets and to disable all external incoming packets with the
                                                    00


               same source address as a local host.
                                                   -2




               For an excellent example of what a spoofing attack might look like visit:
                                              00




               http://www.blinky-lights.org/shimomura-25jan95.html. This includes packet
                                              20




               captures and contains explanations as to what the attacker is trying to
               accomplish as he is doing it.
                                         te
                                      tu




               ARP Spoofing
                                    sti




               ARP (Address Resolution Protocol) is used to map IP addresses to hardware
                                 In




               addresses. A table, usually called the ARP cache, is used to maintain a
                               NS




               correlation between each MAC address and its corresponding IP address. ARP
               provides the protocol rules for making this correlation and providing address
                           SA




               resolution in both directions. When an incoming packet sent to a host machine
               on a network arrives at a router, it asks the ARP program to find a MAC address
                        ©




               that matches the IP address. The ARP program looks in the ARP cache and, if it
               finds the address, provides it so that the packet can be converted to the right
               packet length and format and sent to the machine. If no entry is found for the IP
               address, ARP broadcasts a request packet in a special format to all the
               machines
               Key         on the
                    fingerprint    network
                                = AF19 FA27 to determine
                                            2F94 998D FDB5if any machine
                                                              DE3D       knows
                                                                   F8B5 06E4    who
                                                                             A169   has that IP
                                                                                  4E46
               address. A machine that recognizes the IP address as its own returns a reply so
               indicating. ARP updates the ARP cache for future reference and then sends the
               packet to the MAC address that replied. Here is a sample ARP broadcast query:




© SANS Institute 2000 - 2005                                                          Author retains full rights.
```

## Page 4

```text
               One might deduct that this addressing scheme could also be spoofed to provide




                                                                                                     s.
                                                                                                  ht
               a host with incorrect information “ARP Spoofing involves constructing forged
               ARP request and reply packets. By sending forged ARP replies, a target




                                                                                              rig
               computer could be convinced to send frames destined for computer A to instead
               go to computer B.” (http://packetstorm.securify.com/papers/protocols/intro_to_arp_spoofing.pdf) This




                                                                                          ull
               referred to as ARP poisoning.




                                                                                        f
                                                                                    ins
               There are currently programs that automate the process of ARP poisoning –
               Key fingerprint = AF19 FA27 2F94 998D FDB5 DE3D F8B5 06E4 A169 4E46
               ARPoison, Ettercap, and Parasite. All three have the capability to provide




                                                                                eta
               spoofed ARP packets and therefore redirect transmission, intercept packets,
               and/or perform some type of man in the middle attack.




                                                                            rr
                                                                         ho
               Either enabling MAC binding at a switch or implementing static ARP tables
               achieves prevention of ARP spoofing. MAC binding makes it so that once an
                                                                   A  ut
               address is assigned to an adapter; it cannot be changed without authorization.
               Static ARP management is only realistically achieved in a very small network. In
                                                                5,
               a large dynamic network, it would be impossible to manage the task of keeping
                                                             00


               the entries updated. ARPWATCH, for Unix based systems, monitors changes to
               the ARP cache and alerts administrator as to the changes.
                                                         -2
                                                     00




               Web Spoofing
                                                  20




               As with the other forms of spoofing Web or Hyperlink spoofing provides victims
                                               te




               with false information. Web Spoofing is an attack that allows someone to view
               and modify all web pages sent to a victim's machine. They are able to observe
                                            tu




               any information that is entered into forms by the victim. This can be of particular
                                        sti




               danger due to the nature of information entered into forms, such as addresses,
                                     In




               credit card numbers, bank account numbers, and the passwords that access
               these accounts.
                                NS




               Web Spoofing works on both Internet Explorer and Netscape and is not
                            SA




               necessarily prevented by secure connections. This is due the way that the SSL
               protocol uses certificates to authenticate websites. The attacker can observe
                         ©




               and modify all web pages and form submissions, even when the browser is
               indicating that there is a secure connection. The user usually never sees
               anything        that     is     out     of       the    ordinary    (O’Dwyer,     Frank,
               http://www.brd.ie/papers/sslpaper/sslpaper.html)
               The fingerprint
               Key    attack can= be
                                  AF19implemented     usingFDB5
                                         FA27 2F94 998D      JavaScript   and Web
                                                                    DE3D F8B5  06E4server plug-ins, and
                                                                                    A169 4E46
               works in two parts. First, the attacker causes a browser window to be created
               on the victim's machine, with some of the normal status and menu information
               replaced by identical-looking components supplied by the attacker. Then, the
               attacker causes all Web pages destined for the victim's machine to be routed



© SANS Institute 2000 - 2005                                                                           Author retains full rights.
```

## Page 5

```text
               through the attacker's server. On the attacker's server, the pages are rewritten in
               such a way that their appearance does not change at all, but any actions taken
               by the victim (such as clicking on a link) would be logged by the attacker. In
               addition, any attempt by the victim to load a new page would cause the newly
               loaded page to be routed through the attacker's server, so the attack would




                                                                                          s.
               continue on the new page. The attack is initiated when the victim visits a




                                                                                       ht
               malicious Web page, or receives a malicious email message (if the victim uses




                                                                                   rig
               an HTML-enabled email reader).




                                                                               ull
               Current browsers do not completely prevent Web Spoofing, and there seems to
               be little movement in the direction of addressing this problem. I believe that




                                                                              f
                                                                          ins
               there can be no fully secure electronic commerce on the Web until the Spoofing
               Key fingerprinthas
               vulnerability   = AF19
                                  beenFA27 2F94 998D FDB5 DE3D F8B5 06E4 A169 4E46
                                       addressed.




                                                                      eta
               DNS Spoofing




                                                                   rr
                                                                ho
               DNS spoofing essentially occurs in three ways.

                          •
                                                              ut
                               An attacker compromises a DNS server and changes the
                                                            A
                               hostname to IP address mappings. When someone requests the
                                                         5,
                               URL of one if the altered mappings that person is sent to a
                                                       00


                               machine that is under the complete control of the attacker.
                                                    -2



                          •    An attacker can spoof the responses from DNS server before the
                               real one comes. Guessing the connectionless, UDP sequence
                                                00




                               numbers does this. Sequence numbers are incremented by one,
                                              20




                               which makes this is relatively easy to accomplish. If the attacker
                               can sniff a transaction from the DNS server, her or she will then be
                                           te




                               able to accurately guess the sequence numbering.
                                         tu
                                      sti




                          •    The DNS Cache can be “poisoned” simply sending false replies
                                   In




                               with a high TTL (so that the poisoning will last) to requesting the
                               DNS server. A remote name server that is controlled by attacker,
                               NS




                               that is set up with false name resolutions is called upon, and then
                               cached by the requester. (Erdfelt, Johannes http://www.the-
                           SA




                               project.org/admins/0897-1097/0381.html)
                        ©




               DNS spoofing can be utilized in some of the same ways as web spoofing. If
               someone is directed through a compromised server, any data that is entered
               into a website or online order form can be viewed. Much personal data can be
               gathered by this means. Email can also be redirected through a maligned
               server,
               Key       which= AF19
                    fingerprint couldFA27
                                       be 2F94
                                            especially dangerous
                                                998D FDB5        for 06E4
                                                          DE3D F8B5   companies  who share
                                                                          A169 4E46
               proprietary information via email.

               Some of the precautions to take would involve using the most up to date
               patches for all versions and implementations of DNS.



© SANS Institute 2000 - 2005                                                             Author retains full rights.
```

## Page 6

```text
               Conclusion

               With the current implementations of spoofing, the network security community
               needs to be aware of the gravity and potential cost of these types of attacks.




                                                                                            s.
               People can effectively maintain patching and monitoring of logs to minimize the




                                                                                         ht
               potential damage.




                                                                                     rig
                                                                                 ull
                                                     References




                                                                                f
                                                                            ins
               1) Daemon9, Route, Infinity; “IP Spoofing Demystified (Trust Relationship
               Key  fingerprint Phrack
               Exploitation)”;  = AF19Magazine;
                                       FA27 2F94  998D
                                                1996;   FDB5 DE3D F8B5 06E4 A169 4E46
                                                      http://www.fc.net/phrack/files/p48/p48-14.html;




                                                                        eta
               6/4/01.




                                                                     rr
               2) “IP Address Spoofing and Hijacked Session Attacks”; 1/23/95




                                                                  ho
               http://ciac.llnl.gov/ciac/bulletins/f-08.shtml ; 6/4/01.

                                                             A ut
               3) Morris, Robert T.; “A Weakness in the 4.2BSD Unix TCP/IP Software”;
               http://www.pdos.lcs.mit.edu/rtm/papers/117.pdf; 6/28/01.
                                                          5,
                                                        00


               4) Felten, E., Balfanz, D., Dean, D., Wallach, D.S.; “Web Spoofing, An Internet Con
               Game”; http://bau2.uibk.ac.at/matic/spoofing.htm; 6/26/01.
                                                    -2
                                                 00




               5) O’Dwyer, Frank; “Hyperlink Spoofing: An Attack on SSL Server Authentication”;
               1/3/1997; http://www.brd.ie/papers/sslpaper/sslpaper.html; 6/20/01.
                                              20
                                           te




               6) Volobuev, Yuri; “Playing Redirect Games With ARP and ICMP”;
                                        tu




               http://packetstorm.securify.com/mag/keen/kv7.txt; 6/25/01.
                                     sti




               7) Whalen, Sean; “An Introduction to ARP Spoofing”;
                                   In




               packetstorm.securify.com/papers/protocols/intro_to_arp_spoofing.pdf; 6/25/01.
                               NS




               8) DNS Abuse; http://packetstorm.securify.com/papers/protocols/mi004en.htm;
                           SA




               6/30/01.

               9) Erdfelt, Johannes; “Everything You Ever Wanted to Know About DNS
                        ©




               Spoofing”; http://www.the-project.org/admins/0897-1097/0381.html; 7/1/01.



               Key fingerprint = AF19 FA27 2F94 998D FDB5 DE3D F8B5 06E4 A169 4E46




© SANS Institute 2000 - 2005                                                                 Author retains full rights.
```

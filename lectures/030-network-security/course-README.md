# Lecture 2 - Network Security (01/09)

## Reading

From Berkeley:

- Chapters 25, 26, 27, 30, 32.1-32.4, 34, 35

- N. Riser, “Spoofing: An Overview of Some the Current Spoofing Threats,” SANS Institute, p. 7, 2001 [pdf](spoofing-overview-current-spoofing-threats_893.pdf) [Link ](https://www.giac.org/paper/gsec/893/spoofing-overview-current-spoofing-threats/115055)

### Extra reading

Bruce Schneier on the Security Mindset [LINK](https://www.schneier.com/blog/archives/2008/03/the_security_mi_1.html).

B. Harris & R. Hunt. TCP/IP security threats and attack methods. In Computer Communications, Volume 22, Issue 10, 25 June 1999, Pages 885–897. Available (from inside the ITU) [online](http://www.sciencedirect.com/science/article/pii/S014036649900064X).

S. Ariyapperuma and C. J. Mitchell, Security vulnerabilities in DNS and DNSSEC, In Proc. of Availability, Reliability and Security, 2007 (ARES 2007), pp. 335-342. Available (from inside the ITU) [online](http://ieeexplore.ieee.org/abstract/document/4159821/). Read Sections 1–3 (incl).

[Primer on TCP/IP networking] T. Socolsky and C. Kale, "[A TCP/IP Tutorial](http://tools.ietf.org/html/rfc1180)", RFC 1180, IETF Network Working Group, 1991.

## Exercises

**Setup**

First, set up [Kali Linux](https://www.kali.org), a linux distribution loaded with security tools.

You can install it on your computer/virtual machine or take the easier route of downloading a pre-installed virtual machine image.

[You can use VMware](https://www.vmware.com/products/desktop-hypervisor/workstation-and-fusion) (Workstation Pro for Windows/Linux and Fusion for Mac are free)

or

[virtualbox](https://www.virtualbox.org/)

If you are using vmware or virtualbox you will want to download the file images [here](https://www.offensive-security.com/kali-linux-vm-vmware-virtualbox-image-download/#1572305786534-030ce714-cc3b)

**Kali warm-up exercise**

Launch Kali, login (kali/kali). Click terminal at the top-left to open a terminal. Do the following exercises. Use google/stackoverflow/man pages to find switches for commands.

1. Use the `ls` command to see the files at the top-level.

2. Use the `ls` command with option `-a` to see also hidden files (that is, type `ls -a`).

3. The `wc` command by itself counts the number of lines/words/characters in its input. Try it out. You'll need to press Ctrl-D to signal end-of-input.

4. Use `ls` and `wc` together to count the number of files in `/usr/bin`. Hint: The switch `-1` to ls and `-l` to wc may be helpful.

5. Somewhere under `/usr/share` there is a file named `password.lst`. Use `find` to find this file, then use `cd` to go to the directory containing it. (The tab-key is your friend.) If you find more than one such file, go with the first one.

6. The `password.lst` file contains a small number of common passwords collected from various password database leaks. Use `wc` to check how many passwords it contains.

7. Use `grep` to check which of the following candidate passwords are in the file: `password`, `123`, `password123`, `gangsta`, `computer-scientist`.

8. Check using `grep` whether one of your own commonly-used passwords is on the list.

**Network Exercise**

Practical, on the Kali vm. The point of these exercises is partly to get accustomed to the command-line, partly to work with the (basics of) network security, partly to get acquainted with the OS you will need for the group project later in the course.

1. Start the vm, login (kali/kali).

2. Verify that you can access the internet from the vm. Start Firefox (it's among the icons on the left), access the page **[www.itu.dk](http://www.itu.dk)**.

3. Reboot the VM

4. Start wireshark.

5. Before you do it, predict what traffic you will observe in wireshark when accessing **[www.itu.dk](http://www.itu.dk)**

6. Access **[www.itu.dk](http://www.itu.dk)**. Compare the actual traffic to your expectation. Explain any extra/missing observations.

7. Now access [http://testasp.vulnweb.com/Login.asp?](http://testasp.vulnweb.com/Login.asp?). Observe traffic.

8. What difference is there between the observations you made in #6 and #7? One difference has a very important ramification for network security. Identify it and explain it.

9. Create random credentials and login with them. Which particularly important observation do you make in the traffic?

10. Try to find a commercial website running on standard HTTP. If you cannot find a website running on standard HTTP (or one that does not allow logins via standard HTTP), reflect on why this is the case.

11. Find the IP address of the kali machine. (Hint: `ifconfig` at the command-line)

12. Verify using _ping_ that ip-packets can be sent and received between the kali machine and a web server (e.g. www.google.com).

13. With the ping running, repeat step 9. Use wireshark filters to see only _http_ traffic.

In order to understand more about the traffic observed by wireshark, check [this](https://wiki.wireshark.org/ProtocolReference).

## Material

- Slides: [network-security-slides.pdf](network-security-slides.pdf)
- Spoofing reading: [spoofing-overview-current-spoofing-threats_893.pdf](spoofing-overview-current-spoofing-threats_893.pdf)
- [Quiz](network_security.pdf)

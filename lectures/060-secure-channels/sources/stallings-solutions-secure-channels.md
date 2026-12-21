# Stallings Solutions - Secure Channels.pdf

> Raw text extracted from `Stallings Solutions - Secure Channels.pdf` (2 pages). Images/diagrams are not included; if a page looks empty it was mostly a picture.


## Page 1

```text
                                                                           2025‑09‑23


                     Week 5 ‑ Secure Channels (Stallings Solutions)

Problem 23.3

Given the X.509 certificate shown:


23.3 (a)

Key elements are:

     • owner’s name (Subject, Verisign Digital ID class 1 for John Doe):

 1    Subject:
 2        O=VeriSign, Inc.,
 3        OU=VeriSign Trust Network,
 4        OU=Persona Not Validated,
 5        OU=Digital ID Class 1 - Netscape
 6        CN=John Doe/Email=john.doe@adfa.edu.au


     • public key (RSA key with 512 bit modulus as shown):

 1    Subject Public Key Info:
 2        Public Key Algorithm: rsaEncryption
 3        RSA Public Key: (512 bit)
 4            Modulus (512 bit):
 5                00:98:f2:89:c4:48:e1:3b:2c:c5:d1:48:67:80:53:
 6                d8:eb:4d:4f:ac:31:a9:fd:11:68:94:ba:44:d8:48:
 7                46:0d:fc:5c:6d:89:47:3f:9f:d0:c0:6d:3e:9a:8e:
 8                ec:82:21:48:9b:b9:78:cf:aa:09:61:92:f6:d1:cf:
 9                45:ca:ea:8f:df
10            Exponent: 65537 (0x10001)


     • validity dates (Jan 13 to Mar 13 2000):

 1    Validity
 2        Not Before: Jan 13 00:00:00 2000 GMT
 3        Not After : Mar 13 23:59:59 2000 GMT


     • name of the CA that signed it (Issuer, Verisign Inc):

 1    Issuer:
 2        O=VeriSign, Inc.,
 3        OU=VeriSign Trust Network,
 4        CN=VeriSign Class 1 CA Individual - Persona Not Validated




                                                                                   1
```

## Page 2

```text
                                                                                                       2025‑09‑23


      • type (MD5 with RSA) and value of signature:

  1    Signature Algorithm: md5WithRSAEncryption
  2        5a:71:77:c2:ce:82:26:02:45:41:a5:11:68:d6:99:f0:4c:ce:
  3        7a:ce:80:44:f4:a3:1a:72:43:e9:dc:e1:1a:9b:ec:64:f7:ff:
  4        21:f2:29:89:d6:61:e5:39:bd:04:e7:e5:3d:7b:14:46:d6:eb:
  5        8e:37:b0:cb:ed:38:35:81:1f:40:57:57:58:a5:c0:64:ef:55:
  6        59:c0:79:75:7a:54:47:6a:37:b2:6c:23:6b:57:4d:62:2f:94:
  7        d3:aa:69:9d:3d:64:43:61:a7:a3:e0:b8:09:ac:94:9b:23:38:
  8        e8:1b:0f:e5:1b:6e:e2:fa:32:86:f0:c4:0b:ed:89:d9:16:e4:
  9        a7:77




23.3 (b)

it is an end‑user certificate, as it has:

  1    X509v3 Basic Constraints:
  2       CA:FALSE


this would have to be “ CA:TRUE ” for a CA certificate.


23.3 (c)

The certificate is not valid as it’s validity dates are in the past.


23.3 (d)

The other obvious problem with the algorithms used in this certificate is the use of MD5 in the signature, since
research advances in creating MD5 collisions has led to the development of several techniques for forging new
certificates for different identities that have the same hash, and hence can reuse the same signature, as an exist‑
ing valid certificate. Any still valid certificates using MD5 should be revoked and replaced as soon as possible.


Problem 23.4

There is no single answer for this problem, as it depends on the site, and it’s X.509 certificate. To answer the
questions as for 23.3, you would view the same elements of the certificate as listed above. Note that this will be
an end‑user certificate, as in 23.3.


Problem 23.5

There is no single answer for this problem, as it depends on the authority selected, and it’s X.509 certificate. To
answer the questions as for 23.3, you would view the same elements of the certificate as listed above. Note that
this will be a CA certificate, i.e. have “ CA:TRUE ”.




                                                                                                                 2
```

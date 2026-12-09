---
draft: false
title: "Half an Internet"
title_parts: ["Half an", "Internet"]
date: 2026-12-09T06:50:00-05:00
summary: "Why only half my apps worked today, and why the internet still runs on addresses that ran out in 2011."
cover_credit: "Flex Tape meme, via imgflip"
cover_fit: "contain"
math: false
tags:
  - technology
---

Today half of my internet died. Google worked, YouTube worked, Outlook worked and Claude worked. GitHub did not, Slack did not, and neither did the airline website where I was trying to check in for a flight. Every device on our Wi-Fi had the same problem, while my phone's hotspot worked perfectly. After a morning of restarting the router and blaming my laptop, the answer turned out to be that the internet runs on two different systems at the same time, and only one of them had broken.

I am now fairly sure this also explains my old phone. For months only some of its apps worked at home, I never figured out why, and I complained about it so much that my best friend ended up buying me a new one.

## What is the protocol?

Everything you send over the internet is chopped into small packets, and every packet carries two addresses, where it came from and where it is going, like an envelope. Each router along the way reads the destination, passes the packet one step closer, and the next router does the same until it arrives. The rules for writing and reading those addresses are called the [Internet Protocol](https://en.wikipedia.org/wiki/Internet_Protocol), or IP.

Each address on that envelope has two parts. The first is the IP address, which says which machine the packet is going to. The second is the [port](https://en.wikipedia.org/wiki/Port_(computer_networking)), a separate number from 0 to 65,535 that says which program on that machine should get it, like a flat number next to a building's address. Port 443, for example, means a secure website.

<div style="clear:both;max-width:26em;margin:1.4em auto;border:2px solid #7b4fc9;border-radius:6px;font-size:.92em;overflow:hidden">
<div style="padding:.7em 1em;border-bottom:2px dashed #7b4fc9">
<div style="font-weight:700;letter-spacing:.04em">IP ADDRESS <span style="font-weight:400;opacity:.75">which machine</span></div>
<div><code>8.8.8.8</code></div>
</div>
<div style="padding:.7em 1em;background:rgba(123,79,201,.08)">
<div style="font-weight:700;letter-spacing:.04em">PORT <span style="font-weight:400;opacity:.75">which program</span></div>
<div><code>443</code></div>
</div>
<div style="padding:.5em 1em;border-top:1px solid rgba(123,79,201,.35);font-size:.9em">Written together: <code>8.8.8.8:443</code></div>
</div>

{{< photo float="right" src="ipv4.png" alt="A diagram showing the IPv4 address 172.16.254.1 split into four numbers, each one stored as 8 bits of ones and zeros" caption="An IPv4 address is four numbers from 0 to 255, each stored as 8 bits." credit="Public domain, via Wikimedia Commons" credit_url="https://commons.wikimedia.org/wiki/File:Ipv4_address.svg" >}}

The version almost everything was built on, IPv4, was [written in 1981](https://www.rfc-editor.org/rfc/rfc791). An IPv4 address is 32 bits long and is written as four numbers between 0 and 255, like 8.8.8.8, which belongs to [Google](https://developers.google.com/speed/public-dns). That gives 2<sup>32</sup> possible addresses, about 4.3 billion.

## Why did we need a new one?

In 1981, 4.3 billion sounded endless. The network linked a few hundred computers at universities and military labs, and [Vint Cerf](https://en.wikipedia.org/wiki/Vint_Cerf), one of its designers, has said they saw it as an experiment, never expecting it to hold the whole planet. Then came personal computers, the web and smartphones, and today there are more devices online than there are people.

On 3 February 2011, the Internet Assigned Numbers Authority (IANA), which hands out addresses to the world's regions, [gave away its last blocks](https://www.arin.net/blog/2011/02/03/iana-ipv4-free-pool-depletion). Two months later the Asia-Pacific region, which includes India, became the [first to run out](https://www.route-fifty.com/infrastructure/2011/04/asias-pool-of-ipv4-addresses-is-nearly-dry/283494/).

{{< photo float="right" src="ipv6.png" alt="A diagram of an IPv6 address written as eight groups of four hexadecimal characters separated by colons, with one group expanded into 16 bits" caption="An IPv6 address is eight groups of hexadecimal characters, 128 bits in all." credit="Public domain, via Wikimedia Commons" credit_url="https://commons.wikimedia.org/wiki/File:Ipv6_address.svg" >}}

The replacement had been ready for years. [IPv6](https://en.wikipedia.org/wiki/IPv6), designed in the 1990s, uses 128 bits instead of 32, which gives about 340 undecillion addresses, a 340 followed by 36 zeros. There is no IPv5, because the number 5 had already been taken by an [experimental streaming protocol](https://en.wikipedia.org/wiki/Internet_Stream_Protocol).

Until everyone moved over, the world got by with sharing. Your home router gives each of your devices a [private address](https://en.wikipedia.org/wiki/Private_network) and shows the outside world just one public address. India came online so fast that [Jio](https://en.wikipedia.org/wiki/Jio), India's largest mobile and home internet provider and the one I use, cannot even give each home its own public IPv4 address, so it shares one among many homes through its own equipment. IPv6 has no need for any of this sharing, so it goes straight out.

## Why can't everything just be new?

IPv6 does not work with IPv4. A computer that only understands IPv4 cannot read an IPv6 address at all, and the same is true the other way round. The way around this is to run both. A website that wants to reach everyone has two addresses, one IPv4 and one IPv6, and your device connects using whichever one it can. Getting rid of IPv4 for good would mean upgrading both ends of every connection and every router, server and firewall in between.

The internet has switched systems overnight once before. On 1 January 1983, every computer on [ARPANET](https://en.wikipedia.org/wiki/ARPANET), the research network that grew into the internet, had to switch to the new TCP/IP rules [on the same day](https://en.wikipedia.org/wiki/Flag_day_(computing)). That worked because there were a few hundred machines, run by people who mostly knew each other. Nobody is in charge of billions of devices, so this time the switch is happening slowly, one network at a time, with both systems running side by side.

The bigger problem is that nobody is rewarded for moving first. As long as IPv4 still works for everyone, adding IPv6 costs a company money and changes nothing its users can see. GitHub, which most of the world's programmers depend on, still does not [support IPv6](https://github.com/orgs/community/discussions/10539) in 2026, and neither does Slack. Only this April did Google see [half of its users](https://blog.apnic.net/2026/04/28/google-hits-50-ipv6) reach it over IPv6.

India is the exception. Jio launched in 2016 as a brand new network with no old system to protect, so it built around IPv6 from the start. It [reports](https://www.internetsociety.org/?p=80516) that about 90% of its traffic now goes over IPv6, which helped put India among the countries with the highest IPv6 use in the world.

## Where can it go wrong?

Every device in my house has both an IPv4 and an IPv6 connection to the internet. Google, YouTube and Claude all have IPv6 addresses, so my laptop reached them over IPv6. GitHub and Slack only have IPv4 addresses, so for them it had to use IPv4, which goes through Jio's sharing equipment.

This morning the IPv4 connection broke somewhere just past my router. The router still said IPv4 was connected, but its own test message to Google's 8.8.8.8 got no reply, and my laptop's packets made it past the router and then simply vanished. Nothing in my house was wrong, so restarting the router twice changed nothing. My hotspot worked because it was a completely separate network.

For sites with both addresses, devices use a method called [Happy Eyeballs](https://en.wikipedia.org/wiki/Happy_Eyeballs). They try IPv6 first, and if there is no answer within a fraction of a second, they try IPv4 as well and use whichever connects first. It works whichever one is broken, which is why Google kept working today without me noticing anything. A site that only has an IPv4 address has no backup, so when IPv4 is down it cannot be reached at all. Sites with only an IPv6 address would have the same problem in reverse, but they are rare, because about half the world's users still have no IPv6 and could not reach them. The Wi-Fi says connected, half the apps work, and everything looks like it should be fine, which is exactly what my old phone looked like.

To make things worse, I had a separate problem on my own laptop. My virtual private network (VPN) app, Proton VPN, switches IPv6 off on my laptop when it connects, to stop any traffic [leaking outside the VPN](https://protonvpn.com/support/prevent-ipv6-vpn-leaks). With IPv4 already dead, that one click cut me off from everything.

So if your Wi-Fi says connected and only some apps work, check before you blame your phone. If everything works on mobile data or a friend's hotspot, call your internet provider and tell them IPv4 is down but IPv6 works. It might save you a phone.

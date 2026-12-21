"""Aziz's offline mini labs. Run python lab.py --help for commands."""

import argparse
from ipaddress import IPv4Interface
from random import sample


def subnet(cidr):
    if "/" not in cidr:
        raise ValueError("Include the prefix, for example 192.0.2.30/27")
    interface = IPv4Interface(cidr)
    net = interface.network
    edge = int(net.prefixlen < 31)
    first = net.network_address + edge
    last = net.broadcast_address - edge
    bits = f"{int(interface.ip):032b}"
    split = net.prefixlen
    return (
        f"Network  {net}   Mask  {net.netmask}\n"
        f"Bits     {bits[:split]}|{bits[split:]}  (network|host)\n"
        f"Hosts    {first} to {last}  ({net.num_addresses - 2 * edge})"
    )


def timing(accepted, received, ttl):
    """Inputs are elapsed seconds since issue. Expiry is exclusive."""
    if not 0 <= accepted <= received or ttl <= 0:
        raise ValueError("Require 0 <= accepted <= received and TTL > 0")
    remaining = ttl - received
    status = (f"{remaining}s left" if remaining > 0 else
              "expired on arrival" if remaining == 0 else
              f"{-remaining}s late")
    return (f"Issue to acceptance  {accepted}s\n"
            f"Acceptance to receipt  {received - accepted}s\n"
            f"Total  {received}s  |  {status}")


KANA = "れい いち に さん よん ご ろく なな はち きゅう".split()


def quiz():
    """Practice five different Japanese digits, answering with 0 through 9."""
    score = 0
    for n in sample(range(10), 5):
        answer = input(f"{KANA[n]} > ").strip()
        if answer == str(n):
            score += 1
            print("正解！ Correct.")
        else:
            print(f"{KANA[n]} = {n}")
    print(f"Score  {score}/5")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    network = commands.add_parser("subnet", help="Split an IPv4 address into network and host bits")
    network.add_argument("cidr", help="Example 192.0.2.30/27")
    delay = commands.add_parser("delay", help="Compare delivery time against expiry")
    delay.add_argument("accepted", type=int, help="Seconds from issue to provider acceptance")
    delay.add_argument("received", type=int, help="Seconds from issue to handset receipt")
    delay.add_argument("--ttl", type=int, default=120, help="Lifetime in seconds (default 120)")
    commands.add_parser("kana", help="Read five digits in hiragana")
    args = parser.parse_args()
    try:
        if args.command == "subnet":
            print(subnet(args.cidr))
        elif args.command == "delay":
            print(timing(args.accepted, args.received, args.ttl))
        else:
            quiz()
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()

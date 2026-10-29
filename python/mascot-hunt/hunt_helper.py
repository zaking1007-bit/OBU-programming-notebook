"""Helper for The Missing Mascot. You do NOT need to read or change this file.

The clues are locked: each one can only be read by unlocking it with the
correct answer to the clue before it.
"""

import base64
import hashlib

_VERSION = 'A'
_SECRET = 'obu-cis1703-fall-2026'
_CHECKS = {
    1: '1b1a76075afbed96c29f6555c6d0d7a80c8920c5be62ecb84defd3cf980329d8',
    2: 'd6fc141f93b1850c08af00f554c2fc1f7883777d497c19cff74b73e01f5c8c2c',
    3: 'f4eb34934e32aaa7dd629e868f55f3e3b079692c83a69f35f1028d86ba8f5492',
    4: 'd759cc2e8a7a2eeddf837e809c2652ebda29ed87b2cbfc2510c3e46da0b0830a',
    5: 'e2b6fecb95a9a75d97e6d4c55da421fc4dcf4a0f079a3d1b4f777346c128b036',
    6: '1c26fbfdd58841fb89d012ae15ce3754ff1ae1f544e1528f551d4e7506b3e4bc',
}
_LOCKED = {
    1: 'qsBsbCYB9dbbvFkrO1n8FO0VJc6Ui7JfnX/NDgSPNDeCOqHXmz6lA6GE3J61CnvWupLQimCizGGodO5xg4gGHGFtNJWCijLf5C1FV2rQu7WYp1gVH1FsKvNgd0h26LXI4tECJF3mGre7bQeFB+2FKCC6rItdqlsenv6TNbXpx549Z5ehSzVpF4BrWrbDtQPR/6FS01eQrOzOyHpJ92IuiChwlwndp8wnIQEyf2PaodRkUhq0iEXDvxYin0OQ5NTJh8pKa/MLtYVFilSFM8dlYm8keMs3aNP+UtOoQ00JAlREm+DC6u3fBmkf9hGsBD/ptZX6I41/+P4kHAwi7QHUVHGVbo3DTMn0S3/xZWyO6Qws6IfTJBqKGiwWmVjV5kUxnq/N7K9V1WAx94JscR9Sqfobn8QO1U7+XK62Hn0YsjAoT8JgbesNUf5YbiGHWFA6elJeX/erv7AznXT04Q3d3xNRiTrWkG6Cq7nmkpHq581x3JmF+KZAYT/Mjc5wJ4ayKci3JLTekG8h+c9gkxZSseGmvtiac2JaLbirX12wbJzZUaCYebd8XLL7ZWtQHJr0A8umyXfXb9pneuek+xn+WR3VQADzEAV2blaWkicTG54rFrlsAw==',
    2: 'QHxQO5HxpBraIdI19VDqSOWbcfrvc0WpihHEqPpJTThKUF3uAnXiqsjY+hPiSpPR8ymwZXTtHxTXXoq8KHCRmSXFVEFAuvegZrpN0GmWNFAC2MNyN8jBmXvfevfNm1Rb3da29I6ikOe+s+XyIygUNNXiiMr+bPmXADFZDbjb4FLUUfMvUcxaC3Wiv1YTJcJLaQngG3+gr/9Q8R3v0YHxSl8qlJAKFaUUs6uFBX+IgyRKEPpG/sVuK63FgoeXgU3mJu89hPbkkgbD4L4k85rC/rBiDIUTd+M/4TYwgYzXDmUuaTpnfdql5IHruhFwbn4RScuRdGOAaq8FT5Ww9ErHgc5vaJat8Y1c6U2p6l2n5TpXc23J/zF7UY8yB786RjLkRyeYgxs/NrtlH49v0P29EAAA8HgOlKJUMJTqG00Nfb4UfWyZrlVkkaTt0jupuHuFYV224rqndzu9FEgXEoxOat7xtq1OJ5GYnrt62tPIPenOno+mIcSxWcoWl8P1+bLfaZXdRg2P7U2QPegXIH7YcQTkLSFJTWMWXFwShwc7zwcWc1lvuEok10IETAxhvxlGY0ukFyiIi8zcYfJEZfjKf6K5Z3aQ/4JDpwOaO5bzlcBn74NjpD0rQSYacJnuJ4/6HgjfdNqGW/HHlF2XN7gNm8iXct5wbE+9Ysv/kLe3P6KE4KxFKv1SguZYnx+lzK0klmbrXGDIAQp2gtXGOfwmQ13jmN+Sl16MFx7ueoP8oCC11nXCEmqtEXwUPLNbS5DqKxk+sfbKCgsQn+J2mGuAAQUcpH87h4QZ+KG8P6D6ipllbOOwLjLT1iYhWxB7/wQ+kgqwdKkpI7mtt6kJcM0HXgQB32eHxW4fNgAr/E5xoaWqQQ==',
    3: '/2irRZk7VxAhIY5x74fZPF2t5Elcqk2e33HOTTcK/pzEOi94AWqxTjKD/iM7AwkofuvZMcVgld0IoZBOcjAxIXbS6MkEBSU6YnN4AahpsN3pH3QsasISqHqNPYG0YtDUalcHULAHn8w5P2q/RIueVfDEt/FZdAnQ4Sy2IdwMwRP4xYlh/MQEuvXgdto7qmEIrxHkGbGH2aqgjcMAtRSCrqkY9rRm9Rxop1W89pc9UmKy+XPY90MGQAC8UvHa6ZmeG0Lyg1DPnrTOFvlC28QdLVKC1bYqaFcVLAsVn0mjG+Gg6nK9dETi9r+UsNkRveYKh8b8dIAOaEPThufhfg/OVIbk4qTxBS04G3JPR/L5Zo/H656HaRyaCFRESlC8dvW6/Fyu7NiOJQlL1Nl2HSdkhDBJmqyMnx1d2JNt6tJQUKyt9ODyIYO8Y3KjgcbIuDXxzsMktK+oZJQTfb3kHaoDfiq3UT0OPcbPs3YvuxEqaJmcJVeWVInedpMNTl86I33Gi/bkokFaAXp/63j95iuFwDveY3CR9uimQsgkE7mkAhG0yDnmt/VxCKeulInCt/y19Vwql0aGDLOEnk4HONk7Q/lMX53ymvMH9b2QSxYv0eeC6B1KA+ofPbc4F481PU6j01x88YcDK5VmdCen+CjBy40Xpq9eWEODPxN6SWypWntkYXBAkL6fcH/s+JdYKmmux0QkyyGTkRPiGyGkAtwluVcoLHx5J+NK8LDLE2qDXX7BF3F7Trarig==',
    4: 'frRudmTNnAGW+250Qd7rxkijSsyE3TFgbmviWBPTSUGe0tLWOGCPyvM/VQfRiKUqR7SZ3/RHWpnEtH1/htUqUJfGIlFiTeIdnb6mt+4bHAc1xG0I2B9HEUfztz20XV2y0xOH5tMbYN352jveisFoBcQGnwTdxMCsyYBfvytTqEK8NnHXnyPJOZsXW86/J9NwDSfpxGeklQVTcABJ1dG9lwgAkWMMXhbLT4r9qzA2f0liwjhiZuZBMyy5Yixz8kF4a+JhgX64X7bndUe1uQFwxPFs7nD4RMqrR+LLEJzuQbRY3+ZCz9PztzHZM+HjYiIa1nJyARqgrJCJaj+pUhJP+us7zfgcGvHAqI8E4tvLWb3ojwP/bN2WsNxqSoNFEkhmkiHRxIkUq0sZ6SIsiHLCjQCmTZTALz3HUJ/EqlH4xUin7RqlzxApsp0N7zUy6uEKayS6s4PStqq0SeRQVDYd4X0FhZJ59vl8BgLij9PDwT5VbkLfJHDmxxU9EAjGjzp2eIwB0L51a4YIFE+UoUSq3BMbNWIIq8Fm3jM3vbr5XP+8AC6QE+N+xYixwKVaOezhkuAVNWHjAutWfJeCnBxNFQOq1pICmk8rfJ6SEvt5EVHsBc4e80r7bTbFtGcW7Gm5vWLJvaKOtcDJ',
    5: 'hFcbGSHKzINfpXZY8gSOyX5posK3kEztDT/WgFAb20zbZ7BqJBMCP0Vh6oK5LN7huAj2B2TuyLNgnftWdBgcLu5c0Pl32/TN/DMyNGUzIn5jOdenqkb8tx3tbgfI3I2XzbWL/a9pNtELZiIsH1Ec2idlzYiBpefiJ1aqUbY8owIEXrnaWAlG7kYAYejDDe8S44TFwycR3XuB51xvwk0oTkX4X67pAFaYbXrWs0cFPBEHAxHrQV5JJxFiga+wIJg47nCzlH/z4ZinI4yoNwvM9GjtlMp0mDdkXZLBf/4b8VV4lf7ziSfH8X/jdshrLf4F+Q/qchFygP688yGo/ToXuUfhcxjagLz3ZI4mEq9C9SDq93KUlAdST5J+FMTwb+4GAhaJhO2Ps6EAG05ofrAR3S4x09Uhy+rlcMk9oBC80yagFbpOekLHebSD0Z/AzcmtkDon6tS6J7QxhZt9OYr88YVnm9DA9UrpBlgiceoPoZC/scagpCZKKVGhDU8bfYZp2Mv1',
    6: 'dGmvqxm3hA3wY0B7dPyzFhwhjO/x521F4IAukY6H7lkXPosZ1/320Q6mPu14/EucKpEbbbawPDfgSugg/UjGaAbGS7YbqBd2GD0Ra77DRhFk9PY8XpvybZrmF1nwkfZ0xHUVkBPRh+QTDRrX8V6SsNpFDnEEKeH4ez/vcBRWxloFSHPYYYzDkGCpd6/IU4fHrDN0xe4KE7xN53vIfVKg5ofEGPpVPl6NzIF93iJucgJXtzz0916N9+5rIcmliRCskeAyVuoBOxT34K3r8yTw6gaJ3WupmflkH3RCM9Sv1gz4ceFx9paXJvWCkyHEnZRKE8yN/tItTdAgjZ0B96ENyouIS5DKdviLrr8=',
}


def _norm(answer):
    return str(answer).strip().lower()


def _stream(key, length):
    out = b""
    counter = 0
    while len(out) < length:
        out += hashlib.sha256(key + counter.to_bytes(4, "big")).digest()
        counter += 1
    return out[:length]


def unlock(clue, answer):
    """Check your answer to `clue` (1-6). If it is right, print the next clue."""
    if clue not in _CHECKS:
        print(f"There is no clue {clue}. Clues are numbered 1-6.")
        return False
    digest = hashlib.sha256(f"{_SECRET}|{_VERSION}|{clue}|check|{_norm(answer)}".encode()).hexdigest()
    if digest != _CHECKS[clue]:
        print(f"Clue {clue}: {answer!r} is not quite right. Check your code and try again.")
        return False
    key = hashlib.sha256(f"{_SECRET}|{_VERSION}|{clue}|key|{_norm(answer)}".encode()).digest()
    data = base64.b64decode(_LOCKED[clue])
    text = bytes(a ^ b for a, b in zip(data, _stream(key, len(data)))).decode()
    print("=" * 72)
    print(f"Clue {clue} SOLVED! Copy the text below into your file as a comment.")
    print("=" * 72)
    print(text)
    print("=" * 72)
    return True


def finish(name, hideout):
    """Print your completion code once you have solved Clue 6."""
    if hashlib.sha256(f"{_SECRET}|{_VERSION}|6|check|{_norm(hideout)}".encode()).hexdigest() != _CHECKS[6]:
        print("That is not where Shaz is hidden. Solve Clue 6 first!")
        return None
    raw = f"{_SECRET}|{_VERSION}|done|{_norm(name)}|{_norm(hideout)}"
    code = "SHAZ-" + _VERSION + "-" + hashlib.sha256(raw.encode()).hexdigest()[:6].upper()
    print(f"Completion code for {name}: {code}")
    return code

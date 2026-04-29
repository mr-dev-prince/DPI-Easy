from scapy.all import Raw
from dpi.policy_engine import evaluate_http_payload


def inspect_http(packet):

    if Raw not in packet:
        return

    try:

        payload = packet[Raw].load.decode(
            errors="ignore"
        )

        http_methods = [
            "GET",
            "POST",
            "PUT",
            "DELETE",
            "HEAD"
        ]

        if any(
            payload.startswith(method)
            for method in http_methods
        ):

            print("\n========== HTTP REQUEST ==========")

            lines = payload.split("\r\n")

            print(f"Request : {lines[0]}")

            for line in lines:

                if (
                    line.startswith("Host:")
                    or line.startswith("User-Agent:")
                ):

                    print(line)

            # Policy evaluation
            evaluate_http_payload(payload)

    except Exception:
        pass
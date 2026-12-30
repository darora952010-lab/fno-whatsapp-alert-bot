import os
from dhanhq import DhanContext, dhanhq

def main():
    client_id = os.getenv("DHAN_CLIENT_ID")
    access_token = os.getenv("DHAN_ACCESS_TOKEN")

    if not client_id or not access_token:
        print("ERROR: Dhan credentials are missing.")
        return

    try:
        context = DhanContext(client_id, access_token)
        dhan = dhanhq(context)

        print("Dhan connection created successfully.")

        instruments = dhanhq.fetch_security_list("compact")

        print("Instrument list response received.")
        print(type(instruments))
        print(instruments)

    except Exception as error:
        print("ERROR:", error)


if __name__ == "__main__":
    main()

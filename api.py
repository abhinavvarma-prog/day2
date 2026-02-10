from datetime import datetime, timezone

import plivo
import requests

import config


def _get_client():
    return plivo.RestClient(config.PLIVO_AUTH_ID, config.PLIVO_AUTH_TOKEN)


def get_account_balance():
    try:
        client = _get_client()
        account = client.account.get()
        return {"balance": account.cash_credits}
    except plivo.exceptions.AuthenticationError:
        return {"error": "Authentication failed. Check your PLIVO_AUTH_ID and PLIVO_AUTH_TOKEN."}
    except plivo.exceptions.PlivoRestError as e:
        return {"error": f"Plivo API error: {e}"}
    except requests.exceptions.ConnectionError:
        return {"error": "Connection failed. Check your network or Plivo API status."}


def get_message_logs():
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    try:
        client = _get_client()
        response = client.messages.list(
            message_time__gte=f"{today} 00:00:00",
            message_time__lte=f"{today} 23:59:59",
            limit=20,
            offset=0,
        )
        messages = []
        for msg in response.objects:
            messages.append({
                "to": msg.to_number,
                "status": msg.message_state,
                "time": msg.message_time,
                "error_code": getattr(msg, "error_code", None),
            })
        return {"messages": messages}
    except plivo.exceptions.AuthenticationError:
        return {"error": "Authentication failed. Check your PLIVO_AUTH_ID and PLIVO_AUTH_TOKEN."}
    except plivo.exceptions.PlivoRestError as e:
        return {"error": f"Plivo API error: {e}"}
    except requests.exceptions.ConnectionError:
        return {"error": "Connection failed. Check your network or Plivo API status."}

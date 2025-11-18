import requests
import textwrap

###############Config###################
TENANT_ID = "YOUR_TENANT_ID"
CLIENT_ID = "YOUR_APP_ID"
CLIENT_SECRET = "YOUR_CLIENT_SECRET"
RULE_ID = "YOUR_RULE_ID"
########################################

def kql(filtered):
    kql_list = ",".join(f'"{name}"' for name in filtered)
    kql_dynamic = f"dynamic([{kql_list}])"

    kql_query = textwrap.dedent(f"""
    let HighRiskCountries = {kql_dynamic};

    EntraIdSignInEvents
    | where Timestamp >= ago(90min)
    | where Country in (HighRiskCountries)
    | summarize arg_max(Timestamp, *) by AccountUpn, DeviceName, IPAddress
    | project DeviceName, Country, AccountUpn, IPAddress
    """)
    return kql_query


def graph_call(filtered):
    token_url = f"https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/token"

    token_data = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "scope": "https://graph.microsoft.com/.default",
        "grant_type": "client_credentials"
    }

    token_response = requests.post(token_url, data=token_data)
    token = token_response.json()["access_token"]

    url = f"https://graph.microsoft.com/beta/security/customDetectionRules/{RULE_ID}"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    body = {
        "query": kql(filtered)
    }

    response = requests.patch(url, headers=headers, json=body)
    print("Status:", response.status_code)
    print("Response:", response.text)
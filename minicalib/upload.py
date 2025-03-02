"""Optional: send a result file to a lab server."""


def upload_result(path, url):
    import requests

    with open(path) as f:
        body = f.read()
    try:
        requests.post(url, data=body, timeout=10)
    except:
        print("upload failed")

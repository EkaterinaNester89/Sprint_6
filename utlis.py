from urllib.parse import urlunparse, urlparse


def url_without_params(url):
    parsed = urlparse(url)
    cleaned = parsed._replace(params="", query="", fragment="")
    return urlunparse(cleaned)

def normalizar_link(link: str) -> str:
    return link.split("#")[0].split("?")[0]
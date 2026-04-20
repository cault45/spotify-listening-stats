# code = AQAFvZofrKEIJNM22uYQNvfql_QURMKSEBP4hLg6DMCQ_uy3js8sghwVl8Xi9GDZyVFqMR9vtlvqA1688qmNDTCeJNg11D4xSjTqGP9svDvNpMnZPJtat1pwtAOYU53ABNZihT2c2akKi9aiLuz9pcobjOLSwkgf3pWARBgpXE55kV_HJ9V2PPRQW50OA_ut-yTe9J1vK_BfvpRKM7Cci-4vfdXr-QUky248__W6Znw

# code = AQBdzfRw8ITzwSZ5g2m0ztXp_Z1PahT34MunmXhc_GBybX4wwrvchj-RCkCotJUHdQaM0a3Pza_sI61pheW09rdpxfeakxrkGMNVESph1DpgUJRl8DLjdSkGhMUDM_2t001H0wNWyQAiUIFisBqfts-XQC7hQtYcLPIRBnXTVAw2uMHXqjzuO_HGXMD1LBjoLa4wxDM07zG4KA4pC3GnTI72UYfRu38eMzBDxSMnEe4&state=spotify_test_001

import webbrowser

client_id = "ac659ebc10294d3aa75173aeb8f131ff"
redirect_uri = "http://127.0.0.1:8888/callback"
scope = "user-library-read user-read-recently-played"

auth_url = (
    "https://accounts.spotify.com/authorize"
    f"?client_id={client_id}"
    "&response_type_code"
    f"&redirect_uri={redirect_uri}"
    f"&scope{scope.replace(' ', '%20')}"
)

webbrowser.open(auth_url)

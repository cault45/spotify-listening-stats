# code = AQAFvZofrKEIJNM22uYQNvfql_QURMKSEBP4hLg6DMCQ_uy3js8sghwVl8Xi9GDZyVFqMR9vtlvqA1688qmNDTCeJNg11D4xSjTqGP9svDvNpMnZPJtat1pwtAOYU53ABNZihT2c2akKi9aiLuz9pcobjOLSwkgf3pWARBgpXE55kV_HJ9V2PPRQW50OA_ut-yTe9J1vK_BfvpRKM7Cci-4vfdXr-QUky248__W6Znw

# code = AQBdzfRw8ITzwSZ5g2m0ztXp_Z1PahT34MunmXhc_GBybX4wwrvchj-RCkCotJUHdQaM0a3Pza_sI61pheW09rdpxfeakxrkGMNVESph1DpgUJRl8DLjdSkGhMUDM_2t001H0wNWyQAiUIFisBqfts-XQC7hQtYcLPIRBnXTVAw2uMHXqjzuO_HGXMD1LBjoLa4wxDM07zG4KA4pC3GnTI72UYfRu38eMzBDxSMnEe4&state=spotify_test_001


var client_id = 'ac659ebc10294d3aa75173aeb8f131ff'
var redirect_uri = 'http://127.0.0.1:8888/callback'

var app = express()

app.get('/login', function(req, res) {

  var state = generateRandomString(16);
  var scope = 'user-read-private user-read-email';

  res.redirect('https://accounts.spotify.com/authorize?' +
    querystring.stringify({
      response_type: 'code',
      client_id: client_id,
      scope: scope,
      redirect_uri: redirect_uri,
      state: state
    }));
})

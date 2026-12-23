# nettisivut

Verkkosivustot, yksi kansio per sivusto.

## laplandwhispers.com/

Staattinen sivusto (HTML, CSS, vähän JavaScriptiä). Julkaisu: Cloudflare Pages, juurikansio `laplandwhispers.com`, ei käännösvaihetta.

- `index.html`, `inari/`, `privacy/`, `404.html`: sivut
- `assets/`: kuvat (WebP) ja filmi; `fonts/`: Newsreader ja Albert Sans (OFL)
- `js/site.js`: filmi, mukana kulkeva painike, lomakkeet
- `functions/api/enquiry.js`: lomakkeen vastaanotto (Pages Function; KV-sidos `ENQUIRIES`, valinnainen sähköpostisidos `EMAIL`)
- `_headers`, `_redirects`: välimuisti, esikatselun piilotus hakukoneilta, ohjaukset vanhoista osoitteista

`tools/` sisältää sivut tuottavat skriptit. Ne lukevat kuvat työkoneen kansioista, joten sivuja ei rakenneta tästä reposta sellaisenaan.

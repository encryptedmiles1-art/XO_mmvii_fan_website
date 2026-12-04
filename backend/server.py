from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse
import json
import os


# Album information lives here. The frontend requests one album by its ID.
albums = {
    "kissland": {
        "title": "Kiss Land",
        "artwork": "https://image-cdn-fa.spotifycdn.com/image/ab67616d00001e02e4860d5331509e2c9ee4de10",
        "year": 2013,
        "label": "2013 · THE WORLD BEYOND",
        "description": "A strange new world of neon lights, isolation, and obsession. Where unfamiliar places become beautiful nightmares.",
        "spotify_uri": "spotify:album:3hhDpPtCFuQbppwYgsVhMO",
        "player_mode": "tracks",
        "songs": [
            {"track": 1, "title": "Professional", "description": "An atmospheric opening about fame, ambition, and the emotional distance that can come with success."},
            {"track": 2, "title": "The Town", "description": "A dark reflection on returning to a place shaped by memories, relationships, and change."},
            {"track": 3, "title": "Adaptation", "description": "A song about changing yourself to survive a new life, while feeling the cost of that transformation."},
            {"track": 4, "title": "Love in the Sky", "description": "A hazy, intimate escape into a relationship that feels detached from the outside world."},
            {"track": 5, "title": "Belong to the World", "description": "A conflicted story about desire, attachment, and realizing someone cannot be held onto."},
            {"track": 6, "title": "Live For", "description": "A collaboration about chasing the rush of success and the lifestyle surrounding it."},
            {"track": 7, "title": "Wanderlust", "description": "A restless track about freedom, movement, and refusing to stay in one place."},
            {"track": 8, "title": "Kiss Land", "description": "The album's unsettling centerpiece, exploring temptation and unfamiliar territory."},
            {"track": 9, "title": "Pretty", "description": "A tense song about jealousy, heartbreak, and the darker side of romantic obsession."},
            {"track": 10, "title": "Tears in the Rain", "description": "A reflective closing track about loneliness, fame, and the fear of being forgotten."}
        ]
    },
    "houseofballoons": {
        "title": "House of Balloons",
        "artwork": "https://image-cdn-ak.spotifycdn.com/image/ab67616d00001e02274b406a7e18acebcf743079",
        "year": 2011,
        "label": "2011 · THE BEGINNING",
        "description": "The first chapter: hazy parties, temptation, vulnerability, and the dark atmosphere that introduced the XO universe.",
        "spotify_uri": "spotify:album:7zCODUHkfuRxsUjtuzNqbd",
        "player_mode": "album",
        "songs": [
            {"track": 1, "title": "High for This", "description": "An invitation into a world of heightened sensation, uncertainty, and surrender."},
            {"track": 2, "title": "What You Need", "description": "A complicated connection where desire and emotional distance pull in opposite directions."},
            {"track": 3, "title": "House of Balloons / Glass Table Girls", "description": "Two contrasting halves move from a hazy party atmosphere into a darker, more chaotic world."},
            {"track": 4, "title": "The Morning", "description": "A cool, detached look at excess, ambition, and the lifestyle surrounding the early rise."},
            {"track": 5, "title": "Wicked Games", "description": "A vulnerable confession about intimacy, insecurity, and wanting to be loved despite feeling damaged."},
            {"track": 6, "title": "The Party & The After Party", "description": "A long night shifts from the energy of a party into a blurred, dreamlike after-hours encounter."},
            {"track": 7, "title": "Coming Down", "description": "The emotional crash after a night of escape, with regret and longing taking over."},
            {"track": 8, "title": "Loft Music", "description": "A drifting late-night atmosphere built around isolation, intoxication, and an uncertain connection."},
            {"track": 9, "title": "The Knowing", "description": "A haunting closer about betrayal, heartbreak, and the quiet certainty that something has changed."}
        ]
    },
    "thursday": {
        "title": "Thursday",
        "artwork": "https://image-cdn-fa.spotifycdn.com/image/ab67616d00001e02e01c2631218e2de27765b7d5",
        "year": 2011,
        "label": "2011 · THE SECOND CHAPTER",
        "description": "The second chapter expands the mystery: distance, obsession, fractured relationships, and the feeling of being caught between connection and escape.",
        "spotify_uri": "spotify:album:6F87lH0I09qlrzvCCKc7lz",
        "player_mode": "album",
        "songs": [
            {"track": 1, "title": "Lonely Star", "description": "A relationship shaped by absence, uncertainty, and the need to feel wanted."},
            {"track": 2, "title": "Life of the Party", "description": "A dark, uneasy party scene where excitement and danger sit uncomfortably close together."},
            {"track": 3, "title": "Thursday", "description": "A relationship follows its own rules, built around a particular night and emotional distance."},
            {"track": 4, "title": "The Zone", "description": "A hypnotic collaboration about slipping into a private headspace and shutting out the world."},
            {"track": 5, "title": "The Birds, Pt. 1", "description": "A warning about commitment from someone afraid of the pain that love can bring."},
            {"track": 6, "title": "The Birds, Pt. 2", "description": "The emotional consequences of that warning unfold in a tense and dramatic continuation."},
            {"track": 7, "title": "Gone", "description": "An extended, restless journey through memory, excess, and the desire to disappear."},
            {"track": 8, "title": "Rolling Stone", "description": "A more exposed moment about identity, emotional walls, and the fear of being misunderstood."},
            {"track": 9, "title": "Heaven or Las Vegas", "description": "A blurred, atmospheric finale balancing euphoria, uncertainty, and emotional escape."}
        ]
    },
    "echoesofsilence": {
        "title": "Echoes of Silence",
        "artwork": "https://image-cdn-fa.spotifycdn.com/image/ab67616d00001e0236fb79728dbb379579cef97e",
        "year": 2011,
        "label": "2011 · THE FINAL CHAPTER",
        "description": "The final chapter turns inward: loneliness, consequences, emotional numbness, and the silence left after everything else fades.",
        "spotify_uri": "spotify:album:04hy4jb1GDD00otiwzsFUB",
        "player_mode": "album",
        "songs": [
            {"track": 1, "title": "D.D.", "description": "A dark reinterpretation that turns a familiar melody into something tense and unsettling."},
            {"track": 2, "title": "Montreal", "description": "A distant, reflective track about memory, language, and a connection that cannot quite be reached."},
            {"track": 3, "title": "Outside", "description": "A conflicted encounter explores intimacy, vulnerability, and the boundaries people try to keep."},
            {"track": 4, "title": "XO / The Host", "description": "A two-part descent from the XO world into a shadowy space of temptation and emotional detachment."},
            {"track": 5, "title": "Initiation", "description": "An unsettling story about pressure, power, and being pulled into a world you may not control."},
            {"track": 6, "title": "Same Old Song", "description": "A familiar cycle of desire and disappointment returns, with a guest verse adding another perspective."},
            {"track": 7, "title": "The Fall", "description": "A hazy confession about excess, consequences, and the difficulty of changing direction."},
            {"track": 8, "title": "Next", "description": "A cold, defensive reflection on fame, relationships, and emotional disconnection."},
            {"track": 9, "title": "Echoes of Silence", "description": "A stripped-back closing meditation on heartbreak, loneliness, and the emptiness that remains."}
        ]
    },
    "bbtm": {
        "title": "Beauty Behind the Madness",
        "artwork": "bbtm.jpg",
        "year": 2015,
        "label": "2015 · THE BREAKTHROUGH",
        "description": "The collision of two worlds: the darkness that built the myth and the bright, unavoidable glare of global fame. A record about desire, ambition, vulnerability, and the cost of being seen.",
        "spotify_uri": "spotify:album:28ZKQMoNBB0etKXZ97G2SN",
        "player_mode": "album",
        "songs": [
            {
                "track": 1,
                "title": "Real Life",
                "description": "An opening statement about the tension between the person behind the fame and the character the world expects to see."
            },
            {
                "track": 2,
                "title": "Losers",
                "description": "A restless rejection of conventional success, choosing a life outside the rules rather than chasing approval."
            },
            {
                "track": 3,
                "title": "Tell Your Friends",
                "description": "A confident, cinematic moment of self-invention, success, and the darker habits that travel with it."
            },
            {
                "track": 4,
                "title": "Often",
                "description": "A seductive loop of temptation and repetition, where attraction and emotional detachment blur together."
            },
            {
                "track": 5,
                "title": "The Hills",
                "description": "A portrait of secrecy and double lives, where the public image and private reality barely recognize each other."
            },
            {
                "track": 6,
                "title": "Acquainted",
                "description": "A relationship built on familiarity without certainty, caught between closeness and the fear of commitment."
            },
            {
                "track": 7,
                "title": "Can't Feel My Face",
                "description": "A bright, irresistible pop rush that hides a more complicated relationship with pleasure and dependence."
            },
            {
                "track": 8,
                "title": "Shameless",
                "description": "A confession of desire without apology, revealing how attraction can overpower self-control."
            },
            {
                "track": 9,
                "title": "Earned It",
                "description": "A slow, cinematic expression of devotion and admiration, wrapped in the language of grand romance."
            },
            {
                "track": 10,
                "title": "In the Night",
                "description": "A story of someone carrying pain beneath an outwardly composed surface, searching for escape and tenderness."
            },
            {
                "track": 11,
                "title": "As You Are",
                "description": "A plea for acceptance that recognizes the contradictions and imperfections inside a relationship."
            },
            {
                "track": 12,
                "title": "Dark Times",
                "description": "A weary reflection on mistakes, regret, and the feeling of being trapped in familiar patterns."
            },
            {
                "track": 13,
                "title": "Prisoner",
                "description": "Two people recognize the damage in each other and the strange comfort of being understood by someone equally lost."
            },
            {
                "track": 14,
                "title": "Angel",
                "description": "A soaring farewell about wanting someone to find peace and a better life, even if that means letting them go."
            }
        ]
    },
    "starboy": {
        "title": "Starboy",
        "artwork": "Starboy.jpg",
        "year": 2016,
        "label": "2016 · THE REINVENTION",
        "description": "The old identity burns away. Starboy turns reinvention into a whole visual and sonic universe: sleek production, neon excess, confidence, isolation, and the question of what success actually changes.",
        "spotify_uri": "spotify:album:09fggMHib4YkOtwQNXEBII",
        "player_mode": "album",
        "songs": [
            {
                "track": 1,
                "title": "Starboy",
                "description": "A declaration of reinvention, where success becomes both a new identity and a force that separates the artist from his past."
            },
            {
                "track": 2,
                "title": "Party Monster",
                "description": "A nocturnal rush through excess, attraction, and the blurred boundaries of a life lived after dark."
            },
            {
                "track": 3,
                "title": "False Alarm",
                "description": "A volatile portrait of attraction mixed with danger, where excitement quickly becomes distrust."
            },
            {
                "track": 4,
                "title": "Reminder",
                "description": "A sharp reminder that behind the polished image is still the same artist who built his name on his own terms."
            },
            {
                "track": 5,
                "title": "Rockin'",
                "description": "A carefree, flirtatious escape that chooses the moment over promises or long-term expectations."
            },
            {
                "track": 6,
                "title": "Secrets",
                "description": "A sleek confession about hidden truths and the distance that secrecy creates between two people."
            },
            {
                "track": 7,
                "title": "True Colors",
                "description": "A search for honesty in a relationship, asking whether affection survives when the masks come off."
            },
            {
                "track": 8,
                "title": "Stargirl Interlude",
                "description": "A brief, dreamlike encounter that captures the album's fascination with glamour, intimacy, and mystery."
            },
            {
                "track": 9,
                "title": "Sidewalks",
                "description": "A reflection on the journey from overlooked beginnings to recognition, with success bringing its own complications."
            },
            {
                "track": 10,
                "title": "Six Feet Under",
                "description": "A cold, confident track about ambition, money, and relationships shaped by status and desire."
            },
            {
                "track": 11,
                "title": "Love to Lay",
                "description": "A restless attraction that wants closeness without the responsibility of settling down."
            },
            {
                "track": 12,
                "title": "A Lonely Night",
                "description": "A relationship reaches its limit, turning disappointment into a decision to walk away."
            },
            {
                "track": 13,
                "title": "Attention",
                "description": "A tense exchange about validation, desire, and the need to feel wanted."
            },
            {
                "track": 14,
                "title": "Ordinary Life",
                "description": "A larger-than-life character confronts the emptiness that can hide beneath a glamorous existence."
            },
            {
                "track": 15,
                "title": "Nothing Without You",
                "description": "A rare moment of emotional dependence, admitting that confidence cannot replace genuine connection."
            },
            {
                "track": 16,
                "title": "All I Know",
                "description": "A hazy collaboration about mistrust, temptation, and the difficulty of knowing what is real."
            },
            {
                "track": 17,
                "title": "Die for You",
                "description": "A direct expression of devotion that survives distance, conflict, and the inability to let go."
            },
            {
                "track": 18,
                "title": "I Feel It Coming",
                "description": "A warm, retro-futuristic closer that lets romance and optimism break through the album's darker atmosphere."
            }
        ]
    },
    "mdm": {
        "title": "My Dear Melancholy,",
        "artwork": "mdm.jpg",
        "year": 2018,
        "label": "2018 · THE AFTERMATH · EP",
        "description": "A short return to the shadows. Six songs move through heartbreak, regret, jealousy, and emotional withdrawal, turning a personal aftermath into a tightly wound night-time world.",
        "spotify_uri": "spotify:album:3N88bRVAwQrtKqSV0UgU69",
        "player_mode": "album",
        "songs": [
            {
                "track": 1,
                "title": "Call Out My Name",
                "description": "A raw plea from someone who gave deeply to a relationship and is struggling with the feeling that the love was not returned in the same way."
            },
            {
                "track": 2,
                "title": "Try Me",
                "description": "A late-night invitation that masks vulnerability with confidence, testing whether an old connection still has a pulse."
            },
            {
                "track": 3,
                "title": "Wasted Times",
                "description": "A comparison between past and present love, revealing how memories can make moving forward feel impossible."
            },
            {
                "track": 4,
                "title": "I Was Never There",
                "description": "A bleak, atmospheric portrait of emotional absence, where a person feels disconnected even while surrounded by others."
            },
            {
                "track": 5,
                "title": "Hurt You",
                "description": "A warning about intimacy from someone afraid of being hurt again, even as they recognize their own capacity to cause pain."
            },
            {
                "track": 6,
                "title": "Privilege",
                "description": "A quiet, devastating ending about trying to numb heartbreak and accepting that some losses cannot be negotiated away."
            }
        ]
    },
    "afterhours": {
        "title": "After Hours",
        "artwork": "Afterhours.jpg",
        "year": 2020,
        "label": "2020 · THE RED NIGHT",
        "description": "A descent through regret, excess, and isolation. After Hours follows a character whose nights grow louder as his inner world falls apart, until the album's final moments become a confrontation with himself.",
        "spotify_uri": "spotify:album:4yP0hdKOZPNshxUOjY0cZj",
        "player_mode": "album",
        "songs": [
            {
                "track": 1,
                "title": "Alone Again",
                "description": "A cinematic opening about fame and isolation, where the spotlight cannot protect someone from feeling completely alone."
            },
            {
                "track": 2,
                "title": "Too Late",
                "description": "A relationship reaches a point where apologies may no longer repair the damage that has been done."
            },
            {
                "track": 3,
                "title": "Hardest to Love",
                "description": "An admission that emotional instability and self-sabotage can make someone difficult to stay with."
            },
            {
                "track": 4,
                "title": "Scared to Live",
                "description": "A plea to stop living inside old pain and allow the possibility of a different future."
            },
            {
                "track": 5,
                "title": "Snowchild",
                "description": "A look back at humble beginnings, ambition, and the transformation that came with success."
            },
            {
                "track": 6,
                "title": "Escape from LA",
                "description": "A long, hazy account of temptation and disconnection in a city that offers escape but rarely peace."
            },
            {
                "track": 7,
                "title": "Heartless",
                "description": "A mask of confidence and excess covers a person trying to avoid vulnerability and consequence."
            },
            {
                "track": 8,
                "title": "Faith",
                "description": "A turbulent spiral through nightlife, self-destruction, and the frightening distance between control and collapse."
            },
            {
                "track": 9,
                "title": "Blinding Lights",
                "description": "A desperate rush toward someone who makes the loneliness feel temporarily survivable."
            },
            {
                "track": 10,
                "title": "In Your Eyes",
                "description": "A polished, bittersweet dance track about seeing the truth in someone's eyes even when they refuse to say it."
            },
            {
                "track": 11,
                "title": "Save Your Tears",
                "description": "A regretful encounter with someone from the past, where the damage is visible even beneath a smile."
            },
            {
                "track": 12,
                "title": "Repeat After Me (Interlude)",
                "description": "A hypnotic, possessive inner monologue that blurs memory, jealousy, and the desire to control a fading connection."
            },
            {
                "track": 13,
                "title": "After Hours",
                "description": "The emotional center of the record: a long confession about mistakes, longing, and wanting one more chance."
            },
            {
                "track": 14,
                "title": "Until I Bleed Out",
                "description": "A drained, dreamlike finale about reaching the end of a destructive cycle and feeling unable to keep going."
            }
        ]
    },
    "dawnfm": {
        "title": "Dawn FM",
        "artwork": "dawnfm.jpg",
        "year": 2022,
        "label": "2022 · 103.5 DAWN FM",
        "description": "A radio station between worlds. Guided by a mysterious broadcast, Dawn FM moves through memory, regret, acceptance, and the possibility of finding light after a long period in darkness.",
        "spotify_uri": "spotify:album:2nLOHgzXzwFEpl62zAgCEC",
        "player_mode": "album",
        "songs": [
            {
                "track": 1,
                "title": "Dawn FM",
                "description": "The broadcast begins with an invitation to leave the darkness behind and accept the strange journey ahead."
            },
            {
                "track": 2,
                "title": "Gasoline",
                "description": "A detached, restless reflection on mortality and the fear of what happens when the lights finally go out."
            },
            {
                "track": 3,
                "title": "How Do I Make You Love Me?",
                "description": "A rush of romantic urgency, asking how to break through someone's distance and reach genuine connection."
            },
            {
                "track": 4,
                "title": "Take My Breath",
                "description": "A high-energy dance track that turns attraction and danger into one breathless experience."
            },
            {
                "track": 5,
                "title": "Sacrifice",
                "description": "A conflicted meditation on freedom and commitment, where the desire to stay unattached comes with a price."
            },
            {
                "track": 6,
                "title": "A Tale by Quincy",
                "description": "A spoken reflection on family, inherited pain, and how early experiences shape the way people love."
            },
            {
                "track": 7,
                "title": "Out of Time",
                "description": "A bittersweet realization that the chance to love someone properly may have passed."
            },
            {
                "track": 8,
                "title": "Here We Go... Again",
                "description": "A cool, self-aware look at fame, romance, and the uneasy feeling of repeating the same patterns."
            },
            {
                "track": 9,
                "title": "Best Friends",
                "description": "A friendship crosses into romantic territory, creating a tension neither person can easily ignore."
            },
            {
                "track": 10,
                "title": "Is There Someone Else?",
                "description": "Jealousy and insecurity surface as someone wonders whether the person they love has already moved on."
            },
            {
                "track": 11,
                "title": "Starry Eyes",
                "description": "A tender moment of reassurance, offering care to someone whose past has left them emotionally guarded."
            },
            {
                "track": 12,
                "title": "Every Angel Is Terrifying",
                "description": "A surreal radio advertisement interrupts the journey, turning the idea of paradise into an unsettling spectacle."
            },
            {
                "track": 13,
                "title": "Don't Break My Heart",
                "description": "A vulnerable request for trust from someone who knows how easily a fragile connection can fall apart."
            },
            {
                "track": 14,
                "title": "I Heard You're Married",
                "description": "A discovery changes the emotional landscape, revealing a relationship built on a truth that was kept hidden."
            },
            {
                "track": 15,
                "title": "Less Than Zero",
                "description": "An upbeat sound carries a painful confession about feeling unworthy of love and unable to escape old mistakes."
            },
            {
                "track": 16,
                "title": "Phantom Regret by Jim",
                "description": "The broadcast closes with a spoken guide toward forgiveness, acceptance, and moving beyond regret."
            }
        ]
    },
    "hurryuptomorrow": {
        "title": "Hurry Up Tomorrow",
        "artwork": "Hurry-up-tomorrow.jpg",
        "year": 2025,
        "label": "2025 · THE FINAL CHAPTER",
        "description": "The final chapter of the long-running persona and its universe. A cinematic passage through identity, fame, memory, mortality, and the possibility of becoming someone new.",
        "spotify_uri": "spotify:album:6iyZdOoujtOwiThdAUI8TM",
        "player_mode": "album",
        "songs": [
            {
                "track": 1,
                "title": "Wake Me Up",
                "description": "A dramatic opening that asks to be pulled out of uncertainty, caught between a fading identity and the fear of what comes next."
            },
            {
                "track": 2,
                "title": "Cry for Me",
                "description": "A plea for emotional recognition, wondering whether the pain of a relationship is shared or carried alone."
            },
            {
                "track": 3,
                "title": "I Can't Fucking Sing",
                "description": "A brief, raw fragment that breaks the album's cinematic flow and exposes a moment of frustration."
            },
            {
                "track": 4,
                "title": "São Paulo",
                "description": "A feverish, club-driven burst of energy built around movement, desire, and the chaos of the night."
            },
            {
                "track": 5,
                "title": "Until We're Skin & Bones",
                "description": "A fleeting interlude that narrows the focus to physical presence and the vulnerability beneath performance."
            },
            {
                "track": 6,
                "title": "Baptized in Fear",
                "description": "A tense confrontation with anxiety and the forces that shape identity, belief, and self-perception."
            },
            {
                "track": 7,
                "title": "Open Hearts",
                "description": "A soaring attempt to reach emotional honesty and let someone in despite the risk of being hurt."
            },
            {
                "track": 8,
                "title": "Opening Night",
                "description": "A short transition that feels like stepping onto a stage, with anticipation and uncertainty hanging in the air."
            },
            {
                "track": 9,
                "title": "Reflections Laughing",
                "description": "A sprawling, atmospheric collaboration that turns memory and self-examination into a shifting inner landscape."
            },
            {
                "track": 10,
                "title": "Enjoy the Show",
                "description": "A darkly theatrical moment about spectacle, fame, and the strange distance between performer and audience."
            },
            {
                "track": 11,
                "title": "Given Up on Me",
                "description": "A reflection on being abandoned or misunderstood, and the fear that others have stopped believing in you."
            },
            {
                "track": 12,
                "title": "I Can't Wait to Get There",
                "description": "A restless expression of longing for a future place or state of mind that promises release."
            },
            {
                "track": 13,
                "title": "Timeless",
                "description": "A confident, high-energy track that celebrates presence, status, and a feeling of being larger than the moment."
            },
            {
                "track": 14,
                "title": "Niagara Falls",
                "description": "A flowing, atmospheric meditation on emotional momentum and the feeling of being carried somewhere beyond control."
            },
            {
                "track": 15,
                "title": "Take Me Back to LA",
                "description": "A nostalgic return to a place tied to memory, ambition, and the complicated emotions of an earlier life."
            },
            {
                "track": 16,
                "title": "Big Sleep",
                "description": "A cinematic passage that draws on retro-futuristic textures to explore surrender, rest, and the unknown."
            },
            {
                "track": 17,
                "title": "Give Me Mercy",
                "description": "A plea for compassion from someone confronting the consequences of their own choices."
            },
            {
                "track": 18,
                "title": "Drive",
                "description": "A brief movement through the night, suggesting transition and the search for somewhere beyond the present."
            },
            {
                "track": 19,
                "title": "The Abyss",
                "description": "A haunting duet that faces the pull of disappearance, vulnerability, and the fear of losing oneself."
            },
            {
                "track": 20,
                "title": "Red Terror",
                "description": "A dark, unsettling chapter that brings the album's anxieties and dramatic imagery into sharper focus."
            },
            {
                "track": 21,
                "title": "Without a Warning",
                "description": "A reflection on sudden change and the shock of realizing that a chapter can end before you're ready."
            },
            {
                "track": 22,
                "title": "Hurry Up Tomorrow",
                "description": "The closing statement: a final confrontation with time, identity, and the hope that an ending can also become a beginning."
            }
        ]
    }
}


class XOHandler(BaseHTTPRequestHandler):
    def send_json(self, data, status=200):
        response = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(response)

    def do_HEAD(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        path = urlparse(self.path).path

        if path == "/api/albums":
            album_list = [
                {"id": album_id, "title": album["title"], "year": album["year"]}
                for album_id, album in albums.items()
            ]
            self.send_json(album_list)
            return

        if path.startswith("/api/albums/"):
            album_id = path.split("/")[-1]
            album = albums.get(album_id)
            if album is None:
                self.send_json({"error": "Album not found"}, 404)
                return
            self.send_json(album)
            return

        self.send_json({
            "message": "Welcome to XO WORLD!",
            "available_endpoints": ["/api/albums", "/api/albums/kissland",
                "/api/albums/houseofballoons", "/api/albums/thursday",
                "/api/albums/echoesofsilence", "/api/albums/bbtm", "/api/albums/starboy", "/api/albums/mdm", "/api/albums/afterhours", "/api/albums/dawnfm", "/api/albums/hurryuptomorrow"]
        })


host = "0.0.0.0"
port = int(os.environ.get("PORT", 8000))
server = HTTPServer((host, port), XOHandler)
print(f"XO WORLD API is running on {host}:{port}")
server.serve_forever()

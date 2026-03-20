#!/usr/bin/env python3
"""
Legaltech Brand Name Generator & Domain Checker
Generates 60 brand names and checks .com/.be availability via RDAP.
"""

import urllib.request
import urllib.error
import time
import json

# 60 brand names with etymological roots
NAMES = [
    # Greek roots
    ("Themos", "grec θέμις (thémis)", "justice divine, ordre naturel"),
    ("Arkhé", "grec ἀρχή", "principe premier, fondement"),
    ("Dikaia", "grec δίκαιος", "ce qui est juste, équitable"),
    ("Praxis", "grec πρᾶξις", "action concrète, mise en œuvre"),
    ("Kleos", "grec κλέος", "renommée, ce qu'on obtient en défendant ses droits"),
    ("Eunoia", "grec εὔνοια", "bienveillance, bonne intention"),
    ("Sotira", "grec σωτηρία", "protection, sauvegarde"),
    ("Thaleia", "grec θάλεια", "épanouissement, floraison"),
    ("Phoros", "grec φόρος", "celui qui porte (la cause)"),
    ("Nomos", "grec νόμος", "la règle, la loi naturelle"),

    # Latin roots
    ("Vindar", "latin vindicare", "revendiquer, défendre ses droits"),
    ("Aequo", "latin aequus", "égal, juste, équitable"),
    ("Claro", "latin clarus", "clair, limpide, évident"),
    ("Tutela", "latin tutela", "protection, garde"),
    ("Firmio", "latin firmus", "solide, ferme, fiable"),
    ("Nexara", "latin nexus + ara", "lien sacré, connexion protectrice"),
    ("Resolu", "latin resolvere", "résoudre, dénouer"),
    ("Pactum", "latin pactum", "accord, entente"),
    ("Candeo", "latin candere", "briller, être lumineux"),
    ("Salvor", "latin salvare", "sauver, préserver"),

    # Norse/Celtic roots
    ("Trygg", "norrois tryggr", "sûr, en sécurité, protégé"),
    ("Vordr", "norrois vörðr", "gardien, protecteur"),
    ("Bríga", "celtique brigā", "force, puissance, valeur"),
    ("Fyrd", "vieil anglais fyrd", "défense collective"),
    ("Skjald", "norrois skjöldr", "bouclier, protection"),
    ("Taran", "celtique Taranis", "tonnerre, force de frappe"),
    ("Ailm", "ogham celtique", "arbre de la connaissance, sagesse"),
    ("Danu", "celtique Danu", "rivière nourricière, abondance"),
    ("Runa", "norrois rún", "secret, conseil, mystère résolu"),
    ("Freyr", "norrois Freyr", "seigneur, paix, prospérité"),

    # Sanskrit/Persian roots
    ("Nyaya", "sanskrit न्याय", "justice, logique, raisonnement"),
    ("Dharva", "sanskrit dhruva", "ferme, constant, fiable"),
    ("Raksha", "sanskrit रक्षा", "protection, défense"),
    ("Satva", "sanskrit sattva", "essence pure, vérité"),
    ("Moksha", "sanskrit मोक्ष", "libération, résolution"),
    ("Kshema", "sanskrit क्षेम", "sécurité, bien-être"),
    ("Davar", "persan دادور", "celui qui rend justice"),
    ("Rashn", "persan رشن", "juste, droit (ange de la justice)"),
    ("Mitra", "sanskrit/persan", "ami, allié, contrat"),
    ("Bodhi", "sanskrit बोधि", "éveil, compréhension"),

    # Slavic roots
    ("Pravda", "slave правда", "vérité, justice"),
    ("Zakon", "slave закон", "la loi, la règle"),
    ("Mirno", "slave мирно", "paisible, résolution pacifique"),
    ("Sloga", "slave слога", "harmonie, accord"),
    ("Volya", "slave воля", "volonté, liberté"),

    # Constructed neologisms (blends)
    ("Litigon", "latin litigare + suffixe -on", "combattant du litige, champion"),
    ("Solvea", "latin solvere + suffixe -ea", "celle qui résout"),
    ("Juriva", "latin ius + viva", "le droit vivant, accessible"),
    ("Clareo", "latin clarus + neo", "nouvelle clarté"),
    ("Aegis", "grec αἰγίς", "bouclier protecteur de Zeus"),
    ("Lexora", "latin lex + ora", "la parole du droit"),
    ("Pacifex", "latin pax + facere", "celui qui fait la paix"),
    ("Remida", "latin remedium + ida", "celle qui remédie"),
    ("Validis", "latin validus", "fort, qui a de la valeur"),
    ("Quieto", "latin quietus", "tranquille, résolu, en paix"),
    ("Nordia", "norrois norðr + ia", "guide du nord, direction"),
    ("Fundara", "latin fundare + ara", "fondation sacrée"),
    ("Kreddo", "latin credo", "confiance, je crois"),
    ("Ombudar", "suédois ombudsman", "représentant du peuple"),
    ("Themara", "grec θέμις + ara", "justice sacrée"),
]

def check_domain(name, tld):
    """Check domain availability via RDAP. Returns 'libre' or 'pris'."""
    clean = name.lower().replace("é", "e").replace("í", "i").replace("ö", "o")

    if tld == "com":
        url = f"https://rdap.verisign.com/com/v1/domain/{clean}.com"
    else:
        url = f"https://rdap.dns.be/domain/{clean}.be"

    try:
        req = urllib.request.Request(url, headers={"Accept": "application/rdap+json"})
        resp = urllib.request.urlopen(req, timeout=10)
        # 200 = domain exists = taken
        return "pris"
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return "libre"
        elif e.code == 400:
            return "libre"  # invalid domain format often means not registered
        else:
            return f"err({e.code})"
    except Exception as e:
        return f"err"

def main():
    results = []
    total = len(NAMES)

    for i, (name, origin, meaning) in enumerate(NAMES):
        clean = name.lower().replace("é", "e").replace("í", "i").replace("ö", "o")
        print(f"[{i+1}/{total}] Checking {clean}.com & {clean}.be ...", flush=True)

        com = check_domain(name, "com")
        time.sleep(0.5)
        be = check_domain(name, "be")
        time.sleep(0.5)

        results.append({
            "name": name,
            "clean": clean,
            "com": com,
            "be": be,
            "origin": origin,
            "meaning": meaning,
        })

    # Save raw results
    with open("domain_results.json", "w") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    # Filter: at least one TLD available
    available = [r for r in results if r["com"] == "libre" or r["be"] == "libre"]

    # Print table
    print("\n" + "=" * 100)
    print("RÉSULTATS — Noms avec au moins un domaine libre")
    print("=" * 100)
    print(f"{'Nom':<12} {'.com':<8} {'.be':<8} {'Origine':<28} {'Sens caché'}")
    print("-" * 100)
    for r in available:
        com_mark = "✅ libre" if r["com"] == "libre" else "❌ pris"
        be_mark = "✅ libre" if r["be"] == "libre" else "❌ pris"
        print(f"{r['name']:<12} {com_mark:<8} {be_mark:<8} {r['origin']:<28} {r['meaning']}")

    print(f"\n📊 Total vérifié: {total} | Disponibles (≥1 TLD): {len(available)} | Tout pris: {total - len(available)}")

    # Top 10 branding analysis
    # Prioritize: both free > one free, shorter > longer, pronounceable
    def score(r):
        s = 0
        if r["com"] == "libre": s += 2
        if r["be"] == "libre": s += 1
        if len(r["clean"]) <= 6: s += 1
        return s

    top10 = sorted(available, key=score, reverse=True)[:10]

    print("\n" + "=" * 100)
    print("🏆 TOP 10 — ANALYSE BRANDING")
    print("=" * 100)

    analyses = {
        "Themos": "Son doux et noble, évoque confiance. Facile à prononcer FR/NL/EN. Storytelling: 'Themos, la justice à portée de main' — lien direct avec Thémis sans être juridique.",
        "Vindar": "Sonorité forte et mémorable, évoque 'vaincre' en FR. Fonctionne en 3 langues. Storytelling: 'Vindarez vos droits' — verbe naturel créable.",
        "Trygg": "Ultra-court, percutant, signifie 'sûr' en norrois. Parfait pour une marque tech. Storytelling nordique de fiabilité et protection.",
        "Aequo": "Élégant, évoque 'équité' immédiatement en FR. Sonorité latine premium. Storytelling: 'ex aequo — rétablir l'équilibre'.",
        "Claro": "Universel, signifie 'clair' en plusieurs langues romanes. Très brandable. Storytelling: 'Claro rend le droit clair pour tous'.",
        "Solvea": "Féminin et doux, évoque 'résoudre'. Moderne et tech-friendly. Storytelling: 'Solvea, votre solution' — jeu de mots naturel.",
        "Aegis": "Mythologique et puissant, le bouclier de Zeus. Court et mémorable. Storytelling: protection ultime, connu internationalement.",
        "Runa": "Court, mystérieux, féminin. Évoque sagesse et secrets révélés. Storytelling: 'Runa déchiffre vos droits' — lien avec les runes.",
        "Nexara": "Moderne et construit, évoque connexion et protection. Sonorité tech. Storytelling: 'votre lien vers la résolution'.",
        "Clareo": "Évoque clarté et renouveau. Néologisme frais et mémorable. Storytelling: 'une nouvelle lumière sur vos droits'.",
        "Firmio": "Solide, rassurant, évoque la fermeté. Suffixe -io très tech. Storytelling: 'Firmio, votre appui solide'.",
        "Sotira": "Doux et protecteur, racine grecque noble. Féminin rassurant. Storytelling: 'Sotira veille sur vos intérêts'.",
        "Resolu": "Immédiatement compréhensible en FR, évoque détermination. Storytelling: 'Resolu — chaque litige a sa solution'.",
        "Tutela": "Latin classique, signifie protection. Élégant et sérieux. Storytelling: 'sous la tutela de vos droits'.",
        "Dharva": "Exotique et unique, signifie 'constant/fiable'. Distinctif. Storytelling: 'Dharva, votre constante dans l'incertitude juridique'.",
        "Mirno": "Court et doux, signifie 'paisible'. Rare et disponible. Storytelling: 'Mirno — la paix par la résolution'.",
        "Kreddo": "Évoque 'credo' et crédit/crédibilité. Dynamique. Storytelling: 'Kreddo — croyez en vos droits'.",
        "Satva": "Profond et pur, essence de vérité. Unique. Storytelling: 'Satva — l'essence de votre cause'.",
        "Quieto": "Universel (IT/ES/FR), évoque tranquillité. Storytelling: 'Quieto — retrouvez votre sérénité'.",
        "Davar": "Court et percutant, justice en persan. Distinctif. Storytelling: 'Davar — justice accessible à tous'.",
        "Kshema": "Unique et exotique, sécurité en sanskrit. Storytelling: 'Kshema — votre sécurité juridique'.",
        "Moksha": "Puissant, libération en sanskrit. Storytelling: 'Moksha — libérez-vous de vos litiges'.",
        "Nyaya": "Justice + logique en sanskrit. Court et unique. Storytelling: 'Nyaya — la logique de vos droits'.",
        "Bodhi": "Éveil et compréhension. Doux et connu. Storytelling: 'Bodhi — éveillez vos droits'.",
        "Mitra": "Ami/allié, universel. Court. Storytelling: 'Mitra — votre allié juridique'.",
        "Vordr": "Gardien en norrois. Puissant. Storytelling: 'Vordr veille sur vos droits'.",
        "Sloga": "Harmonie en slave. Doux. Storytelling: 'Sloga — l'harmonie dans vos litiges'.",
        "Volya": "Volonté et liberté. Inspirant. Storytelling: 'Volya — la volonté de vos droits'.",
        "Nordia": "Évoque le nord, guidance. Premium. Storytelling: 'Nordia — votre guide juridique'.",
        "Fundara": "Fondation solide. Rassurant. Storytelling: 'Fundara — le fondement de vos droits'.",
        "Litigon": "Direct et clair sur l'activité. Puissant avec -on. Storytelling: 'Litigon — champion de vos litiges'.",
    }

    for i, r in enumerate(top10, 1):
        com_mark = "✅ libre" if r["com"] == "libre" else "❌ pris"
        be_mark = "✅ libre" if r["be"] == "libre" else "❌ pris"
        analysis = analyses.get(r["name"], "Nom unique avec potentiel branding fort. Sonorité distinctive et mémorable. Storytelling à construire autour de l'étymologie.")
        print(f"\n{'─' * 80}")
        print(f"  #{i} {r['name']}  |  .com: {com_mark}  |  .be: {be_mark}")
        print(f"  Origine: {r['origin']} — «{r['meaning']}»")
        print(f"  🎯 {analysis}")

if __name__ == "__main__":
    main()

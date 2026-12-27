# Voix off TikTok (validée par l'utilisateur le 27/12/2026)
Voix unique : **Houssam**, voice_id `NMWQDQipWXm8HlCLKapi`, modèle `eleven_v4`, connecteur « Elevenlabs MCP ». Jamais une autre voix, jamais voix.py (Microsoft, refusé).

1. `account_get_usage`. Si `tier` = `free` : PAS de voix dans une vidéo publiée (le plan gratuit interdit l'usage commercial, et un audio créé en gratuit reste non commercial après l'abonnement). Si crédits restants (character_limit - character_count) < longueur du texte : pas de voix non plus.
2. Dans le JSON, chaque étape a un champ "voix" : darija marocaine naturelle en écriture arabe, termes techniques et montants en français en toutes lettres (« quinze mille dirhams », « soixante-quinze pour cent »), pas de symboles, pas de balises. 1 200 à 1 450 caractères au total pour les 13 étapes. Avec la voix, ce champ devient le sous-titre.
3. `creative_generate_speech` UNE fois (generations_count 1), prompt = les 13 champs "voix" séparés par une ligne vide. Ne jamais relancer pour réessayer (facturé). Attendre avec `creative_get_flow_run_status`.
4. `creative_transcribe_audio` (eleven_scribe_v1, 0 crédit) avec connect_from = node_id de la voix, même flow_id. `transcripts[0].words` donne les temps de chaque mot : enregistrer cette liste dans mots.json (_save_result_to_file puis jq).
5. Télécharger l'audio (`generations[0].thumbnail_url` ou content_url, domaine elevenlabsusercontent.com) avec curl.
6. `python3 gen_explainer.py contenu.json sortie --audio voix.mp3 --mots mots.json` (ajouter `--stills` pour les images de contrôle). Une erreur « mots décalés » = le texte des champs "voix" diffère du texte envoyé.
7. Buffer : metadata tiktok isAiGenerated true. Ne pas commiter le mp3 seul.

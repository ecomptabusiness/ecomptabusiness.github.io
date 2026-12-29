# Voix off TikTok (validée par l'utilisateur le 27/12/2026)
Voix unique : **Houssam**, voice_id `NMWQDQipWXm8HlCLKapi`, modèle `eleven_v4`, connecteur « Elevenlabs MCP ». Jamais une autre voix, jamais voix.py (Microsoft, refusé).

1. `account_get_usage`. Si `tier` = `free` : PAS de voix dans une vidéo publiée (le plan gratuit interdit l'usage commercial, et un audio créé en gratuit reste non commercial après l'abonnement). Si crédits restants (character_limit - character_count) < longueur du texte : pas de voix non plus.
2. Dans le JSON, chaque étape a un champ "voix" : darija marocaine naturelle en écriture arabe, termes techniques et montants en français en toutes lettres (« quinze mille dirhams », « soixante-quinze pour cent »), pas de symboles, pas de balises. 1 200 à 1 450 caractères au total pour les 13 étapes. Avec la voix, ce champ devient le sous-titre.
3. `creative_generate_speech` UNE fois (generations_count 1), prompt = les 13 champs "voix" séparés par une ligne vide. Ne jamais relancer pour réessayer (facturé). Attendre avec `creative_get_flow_run_status`.
4. `creative_transcribe_audio` (eleven_scribe_v1, 0 crédit) avec connect_from = node_id de la voix, même flow_id. `transcripts[0].words` donne les temps de chaque mot : enregistrer cette liste dans mots.json (_save_result_to_file puis jq).
5. Télécharger l'audio (`generations[0].thumbnail_url` ou content_url, domaine elevenlabsusercontent.com) avec curl.
6. `python3 gen_explainer.py contenu.json sortie --audio voix.mp3 --mots mots.json` (ajouter `--stills` pour les images de contrôle). Une erreur « mots décalés » = le texte des champs "voix" diffère du texte envoyé.
7. Buffer : metadata tiktok isAiGenerated true. Ne pas commiter le mp3 seul.

## Vocabulaire : termes comptables en FRANÇAIS (demande de l'utilisateur, 29/12/2026, pour toutes les vidéos à venir)
Tout terme de comptabilité, de fiscalité ou de paie se dit et s'écrit en français, jamais traduit en arabe, dans "voix", "texte", "titre", "sous", "items", "label" et dans la légende. La darija sert à expliquer autour. L'utilisateur a cité « المخزون » (dire « le stock ») comme exemple à corriger et « le prix de revient » comme bon exemple.
- المخزون → le stock ; الجرد → l'inventaire ; السلعة → les marchandises ; المواد الأولية → les matières premières
- الحسابات → la comptabilité / les comptes ; السنة المحاسبية → l'exercice ; التكلفة → le coût ; ثمن الشرا → le prix d'achat
- الفاتورة → la facture ; التصريح → la déclaration ; الفروقات → les écarts ; ورقة تأكيد → une confirmation ; أوراق العد → les fiches de comptage
- الكليان → le client ; المورد → le fournisseur ; الضريبة → l'impôt / la TVA / l'IS / l'IR ; الأجر → le salaire
Même règle pour tout autre terme du métier. Avant de fabriquer la voix, relire le texte et remplacer les termes restés en arabe. Garder un espace entre une préposition arabe et le mot français (« ب le stock », « ديال la facture ») et faire attention à l'ordre des mots à l'écran.

## Coût constaté
736 crédits pour 1 472 caractères (plan Starter, 29/12/2026) ; l'estimation affichée avant génération était le double.

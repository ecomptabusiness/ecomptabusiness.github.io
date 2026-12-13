# Articles du blog (le plus récent en premier). "corps" est du HTML simple.
ARTICLES = [
{
 "slug": "liquidation-tva-ecriture-comptable",
 "date": "2026-12-13",
 "categorie": "Fiche pratique",
 "titre": "Liquidation de la TVA : l'écriture comptable du mois en 4 lignes",
 "titre_seo": "Écriture de liquidation de la TVA au Maroc (PCM) | eCompta Business",
 "description": "Comment passer l'écriture de liquidation de la TVA selon le plan comptable marocain : comptes 4455, 34552, 34551, 4456 et 3456, avec un exemple chiffré.",
 "chapo": "Chaque mois (ou chaque trimestre), la TVA facturée et la TVA récupérable doivent être soldées pour faire apparaître la TVA due ou le crédit de TVA. Voici l'écriture, compte par compte, selon le plan comptable marocain (PCM).",
 "corps": """
<h2>Les comptes à connaître</h2>
<table><tr><th>Compte</th><th>Intitulé</th><th>Rôle</th></tr>
<tr><td>4455</td><td>État, TVA facturée</td><td>TVA collectée sur les ventes et prestations</td></tr>
<tr><td>34552</td><td>État, TVA récupérable sur charges</td><td>TVA sur achats, services, frais</td></tr>
<tr><td>34551</td><td>État, TVA récupérable sur immobilisations</td><td>TVA sur matériel, véhicules utilitaires, travaux…</td></tr>
<tr><td>4456</td><td>État, TVA due</td><td>Montant à verser à la DGI</td></tr>
<tr><td>3456</td><td>État, crédit de TVA</td><td>TVA récupérable non imputée, reportée sur la période suivante</td></tr></table>

<h2>Exemple : une TVA à payer</h2>
<p>Pour le mois, l'entreprise a facturé 50 000 DH de TVA. Elle a 18 000 DH de TVA récupérable sur charges et 12 000 DH sur immobilisations. La TVA due est donc de 50 000 − 18 000 − 12 000 = <strong>20 000 DH</strong>.</p>
<table><tr><th>Compte</th><th>Débit</th><th>Crédit</th></tr>
<tr><td>4455 État, TVA facturée</td><td class="n">50 000</td><td></td></tr>
<tr><td>34552 État, TVA récupérable sur charges</td><td></td><td class="n">18 000</td></tr>
<tr><td>34551 État, TVA récupérable sur immobilisations</td><td></td><td class="n">12 000</td></tr>
<tr><td>4456 État, TVA due</td><td></td><td class="n">20 000</td></tr></table>
<p>Au paiement : débit 4456 État, TVA due / crédit 5141 Banque, pour 20 000 DH.</p>

<h2>Variante : un crédit de TVA</h2>
<p>Si la TVA récupérable dépasse la TVA facturée, la différence est un crédit de TVA. Exemple : 30 000 DH de TVA facturée et 36 000 DH de TVA récupérable sur charges.</p>
<table><tr><th>Compte</th><th>Débit</th><th>Crédit</th></tr>
<tr><td>4455 État, TVA facturée</td><td class="n">30 000</td><td></td></tr>
<tr><td>3456 État, crédit de TVA</td><td class="n">6 000</td><td></td></tr>
<tr><td>34552 État, TVA récupérable sur charges</td><td></td><td class="n">36 000</td></tr></table>
<p>Le crédit de 6 000 DH est reporté sur la déclaration suivante, où il vient diminuer la TVA due.</p>

<div class="box"><p><strong>Contrôle utile :</strong> le solde du compte 4456 après l'écriture doit correspondre exactement au montant de TVA due de la déclaration déposée sur Simpl-TVA. Un écart signale souvent une facture oubliée dans le relevé des déductions.</p></div>
"""},
{
 "slug": "loi-69-21-delais-de-paiement",
 "date": "2026-12-13",
 "categorie": "Délais de paiement",
 "titre": "Loi 69-21 : quels délais de paiement entre entreprises au Maroc ?",
 "titre_seo": "Loi 69-21 délais de paiement : 60 jours, 120 jours maximum | eCompta Business",
 "description": "Loi 69-21 sur les délais de paiement au Maroc : délai de 60 jours à défaut d'accord, 120 jours maximum s'il est convenu par écrit, point de départ et entreprises concernées.",
 "chapo": "La loi 69-21 encadre les délais de paiement entre entreprises. Deux chiffres sont à retenir : 60 jours à défaut d'accord et 120 jours au maximum. Voici les règles essentielles.",
 "corps": """
<h2>Le délai par défaut : 60 jours</h2>
<p>Si les parties n'ont convenu d'aucun délai, la facture doit être payée dans un délai de <strong>60 jours à compter de la date d'émission de la facture</strong>.</p>

<h2>Le délai maximal : 120 jours</h2>
<p>Les parties peuvent convenir d'un délai plus long, mais il ne peut pas dépasser <strong>120 jours</strong>. Ce délai doit être fixé par écrit avant l'opération (contrat, bon de commande, facture ou bon de livraison).</p>

<h2>Le point de départ</h2>
<ul>
<li>La facture doit être émise avant la fin du mois de la livraison ou de la prestation.</li>
<li>Sans facture, le délai court à partir de la fin du mois de la livraison ou de la prestation.</li>
<li>Pour des opérations répétées dans le même mois, le paiement peut être prévu à la fin du mois suivant.</li>
</ul>

<h2>Qui est concerné ?</h2>
<p>La loi vise les relations entre commerçants et entreprises. Les entreprises dont le chiffre d'affaires annuel est inférieur à 2 millions de DH hors TVA en sont exclues. Le non-respect des délais expose l'entreprise à des pénalités de retard et à une amende.</p>

<div class="box"><p><strong>Bon réflexe :</strong> suivez chaque facture fournisseur avec sa date d'émission, son délai convenu et sa date de paiement. C'est la base des déclarations périodiques prévues par la loi et le meilleur moyen d'éviter les pénalités.</p></div>
<p class="meta">Sources : loi n° 69-21 ; synthèses de Médias24 (janvier 2025) et du Matin (2023). Vérifiez les textes d'application pour les cas particuliers (secteurs soumis à un décret dérogatoire).</p>
"""},
{
 "slug": "agenda-fiscal-janvier-2027",
 "date": "2026-12-13",
 "categorie": "Agenda fiscal",
 "titre": "Agenda fiscal de janvier 2027 : les échéances à ne pas oublier",
 "titre_seo": "Échéances fiscales janvier 2027 au Maroc : TVA, IR, RAS | eCompta Business",
 "description": "Calendrier fiscal de janvier 2027 au Maroc : TVA mensuelle de décembre, TVA du 4e trimestre, IR sur salaires et retenue à la source sur la TVA. Date limite reportée au 1er février.",
 "chapo": "Janvier concentre plusieurs obligations de fin d'année. Comme le 31 janvier 2027 tombe un dimanche, la date limite est reportée au premier jour ouvrable suivant : le lundi 1er février 2027.",
 "corps": """
<h2>À déposer et payer au plus tard le lundi 1er février 2027</h2>
<table><tr><th>Obligation</th><th>Période concernée</th></tr>
<tr><td>Déclaration et paiement de la TVA (régime mensuel)</td><td>Décembre 2026</td></tr>
<tr><td>Déclaration et paiement de la TVA (régime trimestriel)</td><td>4e trimestre 2026 (octobre à décembre)</td></tr>
<tr><td>Versement de l'IR retenu à la source sur les salaires</td><td>Salaires de décembre 2026</td></tr>
<tr><td>Versement de la retenue à la source sur la TVA</td><td>Retenues opérées en décembre 2026</td></tr></table>

<h2>Pourquoi le 1er février ?</h2>
<p>Lorsqu'une échéance tombe un samedi, un dimanche ou un jour férié, elle est reportée au premier jour ouvrable qui suit. Le 31 janvier 2027 est un dimanche, d'où le report au lundi 1er février.</p>

<div class="box"><p><strong>Conseil :</strong> n'attendez pas le dernier jour. Les plateformes de la DGI sont très sollicitées en fin de mois, et la déclaration de TVA doit être accompagnée du relevé des déductions au format EDI.</p></div>
"""},
{
 "slug": "amortissement-lineaire-methode",
 "date": "2026-12-13",
 "categorie": "Fiche pratique",
 "titre": "L'amortissement linéaire en 4 étapes, avec exemple chiffré",
 "titre_seo": "Amortissement linéaire au Maroc : calcul, prorata et écriture | eCompta Business",
 "description": "Calculer un amortissement linéaire au Maroc : taux, annuité, prorata de la première année et écriture comptable (comptes 6193 et 2833), avec un exemple de 120 000 DH.",
 "chapo": "L'amortissement linéaire répartit le coût d'une immobilisation à parts égales sur sa durée d'utilisation. Voici la méthode en 4 étapes avec un matériel acheté 120 000 DH HT et amorti sur 5 ans.",
 "corps": """
<h2>1. Calculer le taux</h2>
<p>Taux = 100 % ÷ durée d'utilisation. Pour 5 ans : 100 % ÷ 5 = <strong>20 % par an</strong>.</p>

<h2>2. Calculer l'annuité</h2>
<p>Annuité = valeur d'origine HT × taux : 120 000 × 20 % = <strong>24 000 DH par an</strong>.</p>

<h2>3. Appliquer le prorata la première année</h2>
<p>L'amortissement est calculé à partir du premier jour du mois d'acquisition. Pour un matériel acquis en juillet et un exercice qui se clôture le 31 décembre, on compte 6 mois : 24 000 × 6/12 = <strong>12 000 DH</strong>.</p>
<table><tr><th>Exercice</th><th>Dotation</th><th>Cumul</th><th>Valeur nette</th></tr>
<tr><td>Année 1 (6 mois)</td><td class="n">12 000</td><td class="n">12 000</td><td class="n">108 000</td></tr>
<tr><td>Années 2 à 5</td><td class="n">24 000 / an</td><td class="n">108 000</td><td class="n">12 000</td></tr>
<tr><td>Année 6 (6 mois)</td><td class="n">12 000</td><td class="n">120 000</td><td class="n">0</td></tr></table>

<h2>4. Passer l'écriture à la clôture</h2>
<table><tr><th>Compte</th><th>Débit</th><th>Crédit</th></tr>
<tr><td>6193 Dotations d'exploitation aux amortissements des immobilisations corporelles</td><td class="n">12 000</td><td></td></tr>
<tr><td>2833 Amortissements des installations techniques, matériel et outillage</td><td></td><td class="n">12 000</td></tr></table>

<div class="box"><p><strong>À retenir :</strong> la base de calcul est le prix d'acquisition hors TVA récupérable, augmenté des frais accessoires (transport, installation). Le prorata décale la fin de l'amortissement sur une 6e année.</p></div>
"""},
{
 "slug": "loi-de-finances-2027-nouveautes",
 "date": "2026-12-12",
 "categorie": "Loi de finances 2027",
 "titre": "Loi de finances 2027 : les principales nouveautés pour les salariés et les entreprises",
 "titre_seo": "Loi de finances 2027 Maroc : IR, IS, auto-entrepreneur | eCompta Business",
 "description": "LF 2027 au Maroc : tranche exonérée d'IR à 60 000 DH, frais professionnels 45 %, IS 40 % pour hydrocarbures et ciment, avance de 3 % à l'import, seuil auto-entrepreneur à 100 000 DH.",
 "chapo": "La loi de finances 2027 a été adoptée par le Parlement le 7 décembre 2026. Voici ses principales mesures fiscales. <strong>Texte à vérifier au Bulletin officiel</strong> tant qu'il n'est pas publié.",
 "corps": """
<h2>IR des salariés (à partir du 1er janvier 2027)</h2>
<table><tr><th>Mesure</th><th>LF 2027</th></tr>
<tr><td>Tranche exonérée du barème</td><td>60 000 DH par an, soit 5 000 DH par mois (au lieu de 40 000 DH)</td></tr>
<tr><td>Frais professionnels</td><td>Taux unique de 45 %, plafonné à 35 000 DH par an</td></tr>
<tr><td>Réduction pour charges de famille</td><td>700 DH par personne à charge, plafond 4 200 DH par an</td></tr>
<tr><td>Indemnité de stage exonérée</td><td>8 000 DH par mois (au lieu de 6 000 DH)</td></tr></table>

<h2>Entreprises</h2>
<ul>
<li><strong>IS à 40 %</strong> pour les sociétés du secteur des hydrocarbures dont le bénéfice atteint au moins 100 millions de DH, et pour le secteur du ciment, pour les exercices ouverts à compter du 1er janvier 2027.</li>
<li><strong>Avance de 3 %</strong> sur la valeur en douane de certains biens importés pour être revendus en l'état, à partir du 1er juillet 2027.</li>
<li><strong>Prix de transfert :</strong> déclaration annuelle des opérations entre sociétés liées d'un montant d'au moins 1 million de DH HT.</li>
<li><strong>Auto-entrepreneur :</strong> le seuil de chiffre d'affaires réalisé avec un même client passe à 100 000 DH (au lieu de 80 000 DH).</li>
</ul>

<div class="box"><p><strong>Attention :</strong> ces mesures sont celles du texte adopté par le Parlement. Les montants et dates d'application définitifs sont ceux publiés au Bulletin officiel et précisés par la note circulaire de la DGI.</p></div>
"""},
]

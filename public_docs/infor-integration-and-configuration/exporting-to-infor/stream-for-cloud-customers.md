# Stream pour les clients cloud

#### Pour activer les paramètres Stream dans DocBits <a href="#to-enable-stream-settings-in-docbits" id="to-enable-stream-settings-in-docbits"></a>

Accédez à **Paramètres → Traitement des documents → Module → Document Integration** et ouvrez la carte **BOD Connection Stream** (marquée « Cloud only feature »).

<figure><img src="../../.gitbook/assets/image (223).png" alt="Paramètre BOD Connection Stream désactivé avec la mention Cloud only feature"><figcaption></figcaption></figure>

L'activation de **BOD Connection Stream** ouvre une boîte de dialogue de confirmation ; confirmez-la pour créer la connexion. DocBits affiche alors un **Stream Name**. Le champ est en lecture seule ; utilisez l'icône de copie à côté pour copier le nom. Rendez-vous ensuite dans Infor _→ OS → ION → Data Flows._ Vous devez y configurer un nouveau flux de données (data flow) qui utilise le Stream Name. Il devrait ressembler à ceci :

<figure><img src="../../.gitbook/assets/image (225).png" alt="Schéma de flux de données ION d'une étape M3 vers une étape DocBits Sandbox en passant par Clean Line Numbers"><figcaption></figcaption></figure>

**Guides associés** · [Export vers Infor](README.md)

# Intégration du formulaire Studio avec Mindus Forge

Remplace ces 4 fichiers dans ton projet Studio (mêmes chemins), puis redéploie le site.

| Fichier | Changement |
|---|---|
| `site/assets/js/config.js` | `formEndpoint` = `https://forge.indpns.com/api/forms/studio/contact` ; `formProvider` = « Mindus Forge (INDPNS) » (affiché dans la politique de confidentialité). Le reste du fichier est inchangé. |
| `site/assets/js/forms.js` | Envoi JSON vers Forge ; réveil du backend dès l'ouverture de la page ; message « Envoi en cours… » ; une nouvelle tentative automatique si Forge est lent ou indisponible (délai max 25 s) ; erreurs du serveur affichées sur les champs concernés ; message dédié si trop d'envois. En cas d'échec, le texte reste affiché avec les boutons e-mail / WhatsApp / copier. |
| `site/assets/js/translations.js` | 2 nouveaux messages (`msg.sending`, `msg.rate`) en anglais, français et espagnol. |
| `site/_headers` | Le navigateur peut appeler `forge.indpns.com` (remplace Formspree / Web3Forms). Utile si le site passe sur Cloudflare ; sans effet sur Render. |

## À faire de ton côté
1. Déployer d'abord le côté Forge (zip « INDPNS_Forge-Studio-formulaire-contact ») avec `FORMS_STUDIO_TO` dans Render.
2. Déployer ces 4 fichiers.
3. Remplir dans `config.js` : `email` et `whatsapp` (boutons de secours si Forge est injoignable) et les infos `legal` (dont `retention`, durée de conservation des messages).
4. Envoyer un vrai message de test depuis https://studio.indpns.com/contact.

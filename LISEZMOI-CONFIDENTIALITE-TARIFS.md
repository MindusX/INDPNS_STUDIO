# Mise à jour Studio : pages légales et tarifs

Remplace ces fichiers dans ton projet (mêmes chemins), puis redéploie le site.

| Fichier | Changement |
|---|---|
| `site/privacy.html` | Politique de confidentialité complétée : responsable (Indpns, République dominicaine), DPO, destinataires (Mindus Forge + Render), transferts, sécurité, conservation, droits, modifications. |
| `site/legal.html` | Mentions légales complétées : éditeur, adresse, e-mails, hébergeur Render, propriété intellectuelle. |
| `site/terms.html` | Conditions complétées : usage responsable, propriété intellectuelle, disponibilité, modifications, droit et tribunaux de la République dominicaine. |
| `site/pricing.html` | Nouvelle grille de tarifs en fourchettes USD, section « tarif juste partout dans le monde », prix de maintenance, devis sur mesure au-delà de 4 000 $. |
| `site/services.html` | Prix par service alignés sur la nouvelle grille. |
| `site/faq.html`, `site/index.html` | Réponses « prix fixes ? » et « devise ? » mises à jour (HTML + données structurées). |
| `site/assets/js/translations.js` | Textes EN / FR / ES correspondants. |

Source des infos légales : pages /notice, /privacy et /terme de https://forge.indpns.com (publiées par Indpns).

## À compléter de ton côté (Forge ne les publie pas)
Dans `site/assets/js/config.js`, bloc `legal` : `status` (forme juridique), `registration`, `taxId`, `director`.
Ces 4 lignes de `legal.html` affichent « [à confirmer] » tant qu'elles sont vides.

## À vérifier
- Hébergeur indiqué : Render (comme Forge). Si le site reste sur Cloudflare Pages, corrige `legal.html` et `privacy.html`.
- E-mails utilisés : contact@, support@ et dpo@mindusforge.dev (ceux publiés par Forge).
- Forge indique deux durées pour les journaux (6 mois sur /privacy, 13 mois sur /notice). J'ai repris 6 mois.
- Les montants de la grille sont des propositions à ajuster à ta réalité.
- Non modifié : les tranches de budget du formulaire de contact.

## Attention
Le dossier `source/` n'est plus synchronisé avec `site/` (intégration Forge, styles). Ne lance pas `build.py` : il écraserait ces pages. Seul `site/` a été modifié.

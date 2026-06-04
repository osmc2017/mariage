import streamlit as st

# Configuration de la page Streamlit pour un affichage optimal
st.set_page_config(
    page_title="Beau Mariage - Note de Cadrage CRM",
    page_icon="📜",
    layout="centered"
)

# Optionnel : Un en-tête discret pour l'interface Streamlit
st.title("📂 Espace Livrables Business Analyst")
st.caption("Visualisation de la note de cadrage stratégique pour le projet CRM.")

# Code HTML/CSS complet intégrant la note de cadrage avec son design premium
html_content = """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Montserrat:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    
    <style>
        * { box-sizing: border-box; }
        body {
            background-color: #FAFAF7; /* Blanc soie */
            font-family: 'Montserrat', sans-serif;
            color: #2F3538;
            margin: 0;
            padding: 20px 10px;
        }
        .document-container {
            background-color: #FAFAF7;
            width: 100%;
            margin: 0 auto;
            padding: 30px 40px;
            position: relative;
        }
        .document-container::before {
            content: '';
            position: absolute;
            top: 5px;
            bottom: 5px;
            left: 5px;
            right: 5px;
            border: 1px solid #D5C7B6;
            pointer-events: none;
            z-index: 10;
        }
        .top-brand-bar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid #EBE4DB;
            padding-bottom: 12px;
            margin-bottom: 40px;
        }
        .brand-logo {
            font-family: 'Cormorant Garamond', serif;
            font-size: 18px;
            font-weight: 700;
            letter-spacing: 3px;
            color: #556B2F;
            text-transform: uppercase;
        }
        .document-tag {
            font-size: 10px;
            letter-spacing: 2px;
            text-transform: uppercase;
            color: #A39382;
            font-weight: 500;
        }
        h1 {
            font-family: 'Cormorant Garamond', serif;
            font-size: 40px;
            font-weight: 500;
            line-height: 1.2;
            color: #38423B;
            margin: 0 0 10px 0;
            letter-spacing: 1px;
            text-transform: uppercase;
        }
        h2 {
            font-family: 'Cormorant Garamond', serif;
            font-size: 22px;
            font-weight: 600;
            color: #556B2F;
            margin: 45px 0 20px 0;
            letter-spacing: 1px;
            text-transform: uppercase;
            border-bottom: 1.5px solid #D5C7B6;
            padding-bottom: 6px;
            display: flex;
            align-items: center;
            gap: 12px;
        }
        h2 i { font-size: 18px; color: #A39382; }
        p {
            font-size: 13px;
            line-height: 1.7;
            margin: 0 0 16px 0;
            color: #4C5255;
            text-align: justify;
        }
        .meta-box {
            background-color: #F4F0EA;
            border-left: 4px solid #556B2F;
            padding: 22px 28px;
            margin: 35px 0;
            border-radius: 0 8px 8px 0;
        }
        .meta-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 16px;
        }
        .meta-item { font-size: 12px; line-height: 1.5; }
        .meta-label {
            font-weight: 600;
            color: #556B2F;
            text-transform: uppercase;
            font-size: 9.5px;
            letter-spacing: 1px;
            display: block;
            margin-bottom: 3px;
        }
        .meta-value { color: #38423B; }
        .grid-layout-2 {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
            margin-bottom: 25px;
        }
        ul.premium-list { list-style: none; padding: 0; margin: 0 0 15px 0; }
        ul.premium-list li {
            position: relative;
            padding-left: 22px;
            font-size: 12.5px;
            line-height: 1.7;
            margin-bottom: 10px;
            color: #4C5255;
        }
        ul.premium-list li::before {
            content: '✦';
            position: absolute;
            left: 0;
            top: 0;
            color: #D5C7B6;
            font-size: 11px;
        }
        .info-card {
            background-color: #F8F6F2;
            border: 1px solid #E6DFD5;
            border-radius: 6px;
            padding: 18px 22px;
            margin-bottom: 15px;
        }
        .info-card-title {
            font-weight: 600;
            font-size: 11.5px;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: #556B2F;
            margin-bottom: 8px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        table.premium-table {
            width: 100%;
            border-collapse: collapse;
            margin: 25px 0;
            font-size: 12px;
        }
        table.premium-table th {
            background-color: #556B2F;
            color: #FAFAF7;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 1px;
            padding: 12px 14px;
            font-size: 10px;
            text-align: left;
        }
        table.premium-table td {
            padding: 12px 14px;
            border-bottom: 1px solid #EBE4DB;
            color: #4C5255;
            vertical-align: top;
            line-height: 1.6;
        }
        table.premium-table tr:nth-child(even) td { background-color: #F8F6F2; }
        table.premium-table tr:last-child td { border-bottom: 2px solid #D5C7B6; }
        .objectives-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin: 20px 0;
        }
        .objective-item {
            background: #FAFAF7;
            border: 1px solid #EBE4DB;
            border-left: 3.5px solid #D5C7B6;
            padding: 18px;
            border-radius: 4px;
        }
        .objective-item h4 {
            font-family: 'Cormorant Garamond', serif;
            font-size: 17px;
            font-weight: 700;
            color: #556B2F;
            margin: 0 0 8px 0;
        }
        .objective-item p { font-size: 12px; margin: 0; }
        .risk-item {
            background-color: #FAF4F4;
            border-left: 4px solid #C98B8B;
            border-radius: 4px;
            padding: 15px 20px;
            margin-bottom: 16px;
        }
        .risk-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 8px;
        }
        .risk-name { font-weight: 600; font-size: 12px; text-transform: uppercase; color: #7E4A4A; }
        .risk-status { display: flex; gap: 8px; font-size: 9px; font-weight: 600; }
        .prob-tag { background-color: #ECD3D3; color: #7E4A4A; padding: 3px 8px; border-radius: 3px; }
        .impact-tag { background-color: #7E4A4A; color: #FAFAF7; padding: 3px 8px; border-radius: 3px; }
        .risk-solution {
            font-size: 11px;
            margin-top: 8px;
            padding-top: 8px;
            border-top: 1px dashed rgba(201, 139, 139, 0.4);
            color: #5C6266;
        }
        .signatures-section {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 15px;
            margin-top: 40px;
        }
        .signature-card {
            border: 1px solid #EBE4DB;
            background-color: #FAFAF7;
            padding: 12px;
            text-align: center;
            height: 110px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }
        .signature-role { font-size: 9px; font-weight: 600; color: #556B2F; text-transform: uppercase; }
        .signature-placeholder { border-top: 1px dashed #D5C7B6; font-size: 8px; color: #A39382; text-transform: uppercase; }
        .doc-footer {
            margin-top: 60px;
            border-top: 1px solid #EBE4DB;
            padding-top: 15px;
            display: flex;
            justify-content: space-between;
            font-size: 9.5px;
            color: #939C9F;
            text-transform: uppercase;
        }
    </style>
</head>
<body>
    <div class="document-container">
        <div class="top-brand-bar">
            <span class="brand-logo">Beau Mariage</span>
            <span class="document-tag">Projet CRM — Note de Cadrage</span>
        </div>

        <div style="text-align: center; margin: 30px 0 20px 0;">
            <h1>Note de Cadrage</h1>
            <p style="font-family: 'Cormorant Garamond', serif; font-size: 19px; font-style: italic; color: #A39382; margin: 0;">
                Alignement stratégique, périmètre opérationnel et gouvernance de l'avant-projet.
            </p>
        </div>

        <div class="meta-box">
            <div class="meta-grid">
                <div class="meta-item"><span class="meta-label">Commanditaire / Sponsor</span><span class="meta-value">Directeur Général[cite: 1]</span></div>
                <div class="meta-item"><span class="meta-label">Date de mise à jour</span><span class="meta-value">Juin 2025[cite: 1]</span></div>
                <div class="meta-item"><span class="meta-label">Intervenant</span><span class="meta-value">Business Analyst[cite: 2]</span></div>
                <div class="meta-item"><span class="meta-label">Version &amp; Statut</span><span class="meta-value">v1.0 — En attente[cite: 1]</span></div>
            </div>
        </div>

        <div class="section">
            <h2><i class="fa-solid fa-hotel"></i> 1. Contexte Général &amp; Identité</h2>
            <div class="grid-layout-2">
                <div>
                    <p>Fondée en <strong>2001</strong>, la société <strong>Beau Mariage</strong> s'est forgé une expertise dans la <strong>vente d'accessoires de mariage</strong>[cite: 1]. L'entreprise déploie un modèle <strong>100% e-commerce</strong>[cite: 1].</p>
                </div>
                <div>
                    <p>Beau Mariage engage une <strong>démarche de transformation digitale</strong> visant à moderniser sa gestion interne et externe[cite: 1].</p>
                </div>
            </div>
        </div>

        <div class="section">
            <h2><i class="fa-solid fa-magnifying-glass"></i> 2. Problématique &amp; Solution</h2>
            <div class="grid-layout-2">
                <div class="info-card">
                    <div class="info-card-title"><i class="fa-solid fa-triangle-exclamation"></i> Constat Actuel</div>
                    <p style="font-size: 11.5px; margin-bottom: 0;">Absence d'un outil transverse[cite: 1]. Les données sont éparpillées[cite: 1] et un pilotage en temps réel est impossible[cite: 1].</p>
                </div>
                <div class="info-card" style="border-left: 3px solid #D5C7B6;">
                    <div class="info-card-title" style="color: #A39382;"><i class="fa-solid fa-lightbulb"></i> Solution Retenue</div>
                    <p style="font-size: 11.5px; margin-bottom: 0;">Sélection d’un <strong>progiciel CRM</strong> du marché (Open Source ou payant) connecté au site e-commerce[cite: 1].</p>
                </div>
            </div>
        </div>

        <div class="section">
            <h2><i class="fa-solid fa-bullseye"></i> 3. Objectifs Stratégiques</h2>
            <div class="objectives-grid">
                <div class="objective-item"><h4>Axe Tiers</h4><p>Centraliser la relation clients &amp; fournisseurs[cite: 1].</p></div>
                <div class="objective-item"><h4>Axe Commercial</h4><p>Gérer le catalogue, automatiser commandes et factures[cite: 1].</p></div>
                <div class="objective-item"><h4>Axe Marketing</h4><p>Campagnes ciblées depuis l'outil[cite: 1].</p></div>
                <div class="objective-item"><h4>Axe Décisionnel</h4><p>KPI en temps réel et vision à 360°[cite: 1].</p></div>
            </div>
        </div>

        <div class="section">
            <h2><i class="fa-solid fa-crop-simple"></i> 4. Périmètre (Scope)</h2>
            <table class="premium-table">
                <thead>
                    <tr>
                        <th>In Scope</th>
                        <th style="background-color: #8E7C6B;">Out of Scope</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>
                            <ul class="premium-list">
                                <li>Audit de l'existant et besoins[cite: 1].</li>
                                <li>Benchmark CRM (Open vs Payant)[cite: 1].</li>
                                <li>Compatibilité API e-commerce[cite: 1].</li>
                            </ul>
                        </td>
                        <td>
                            <ul class="premium-list">
                                <li>CRM propriétaire sur-mesure[cite: 1].</li>
                                <li>Refonte graphique du site web[cite: 1].</li>
                                <li>Déploiement et formation[cite: 1].</li>
                            </ul>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>

        <div class="section">
            <h2><i class="fa-solid fa-shield-halved"></i> 5. Risques &amp; Mitigation</h2>
            <div class="risk-item">
                <div class="risk-top">
                    <span class="risk-name">Risque Humain : Rejet utilisateur</span>
                    <div class="risk-status"><span class="prob-tag">Élevée</span><span class="impact-tag">Fort</span></div>
                </div>
                <div class="risk-solution"><strong>Mitigation :</strong> Impliquer les commerciaux dès le benchmark[cite: 1].</div>
            </div>
            <div class="risk-item" style="border-left-color: #8E7C6B; background-color: #F7F5F2;">
                <div class="risk-top">
                    <span class="risk-name" style="color: #6E5C4E;">Risque Technique : API complexes</span>
                    <div class="risk-status"><span class="prob-tag" style="background-color: #E2DBD3; color: #6E5C4E;">Moyenne</span><span class="impact-tag" style="background-color: #6E5C4E;">Fort</span></div>
                </div>
                <div class="risk-solution" style="color: #5C6266;"><strong>Mitigation :</strong> Intégrer les contraintes API comme critère éliminatoire[cite: 1].</div>
            </div>
        </div>

        <div class="section">
            <h2><i class="fa-solid fa-file-signature"></i> 6. Approbation</h2>
            <div class="signatures-section">
                <div class="signature-card"><span class="signature-role">Sponsor (DG)</span><span class="signature-placeholder">Signature[cite: 1]</span></div>
                <div class="signature-card"><span class="signature-role">Chef de Projet</span><span class="signature-placeholder">Signature[cite: 1]</span></div>
                <div class="signature-card"><span class="signature-role">IT Manager</span><span class="signature-placeholder">Signature[cite: 1]</span></div>
                <div class="signature-card"><span class="signature-role">Finances</span><span class="signature-placeholder">Signature[cite: 1]</span></div>
            </div>
        </div>

        <div class="doc-footer">
            <span>Beau Mariage S.A.</span>
            <span>Confidentiel</span>
        </div>
    </div>
</body>
</html>
"""

# Rendu de la note de cadrage via le composant HTML natif de Streamlit
st.components.v1.html(html_content, height=1950, scrolling=True)

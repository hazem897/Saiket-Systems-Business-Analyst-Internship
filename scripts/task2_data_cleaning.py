{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "69dd819e-811a-4187-8abf-8b0f476f612f",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Lignes avant nettoyage : 7043\n",
      "Valeurs manquantes detectees dans TotalCharges apres conversion : 11\n",
      "Valeurs manquantes restantes (total) : 0\n",
      "Doublons (lignes identiques)      : 0\n",
      "Doublons (customerID en double)   : 0\n",
      "\n",
      "Noms de colonnes apres standardisation :\n",
      "['customerid', 'gender', 'seniorcitizen', 'partner', 'dependents', 'tenure', 'phoneservice', 'multiplelines', 'internetservice', 'onlinesecurity', 'onlinebackup', 'deviceprotection', 'techsupport', 'streamingtv', 'streamingmovies', 'contract', 'paperlessbilling', 'paymentmethod', 'monthlycharges', 'totalcharges', 'churn']\n",
      "\n",
      "Lignes apres nettoyage : 7043\n",
      "\n",
      "Fichier nettoye sauvegarde : C:/Users/starinfo/Desktop/projet_system/data/telco_churn_cleaned.csv\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "import os\n",
    "\n",
    "# Charger le dataset\n",
    "df = pd.read_csv(\"C:/Users/starinfo/Desktop/projet_system/Telco_Customer_Churn_Dataset  (3).csv\")\n",
    "print(f\"Lignes avant nettoyage : {len(df)}\")\n",
    "\n",
    "# 1. TotalCharges est en texte car 11 lignes contiennent \" \" (espace) au lieu d'un nombre.\n",
    "df[\"TotalCharges\"] = df[\"TotalCharges\"].replace(\" \", pd.NA)\n",
    "df[\"TotalCharges\"] = pd.to_numeric(df[\"TotalCharges\"], errors=\"coerce\")\n",
    "\n",
    "nb_missing = df[\"TotalCharges\"].isna().sum()\n",
    "print(f\"Valeurs manquantes detectees dans TotalCharges apres conversion : {nb_missing}\")\n",
    "\n",
    "# Imputation logique : tenure = 0 -> TotalCharges = 0\n",
    "df.loc[df[\"tenure\"] == 0, \"TotalCharges\"] = df.loc[df[\"tenure\"] == 0, \"TotalCharges\"].fillna(0)\n",
    "\n",
    "# Securite : imputation generale (mediane / mode) s'il restait d'autres NaN\n",
    "for col in df.select_dtypes(include=\"number\").columns:\n",
    "    if df[col].isna().sum() > 0:\n",
    "        df[col] = df[col].fillna(df[col].median())\n",
    "\n",
    "for col in df.select_dtypes(include=\"object\").columns:\n",
    "    if df[col].isna().sum() > 0:\n",
    "        df[col] = df[col].fillna(df[col].mode()[0])\n",
    "\n",
    "print(f\"Valeurs manquantes restantes (total) : {df.isna().sum().sum()}\")\n",
    "\n",
    "# 2. Suppression des doublons\n",
    "doublons_complets = df.duplicated().sum()\n",
    "doublons_id = df.duplicated(subset=\"customerID\").sum()\n",
    "print(f\"Doublons (lignes identiques)      : {doublons_complets}\")\n",
    "print(f\"Doublons (customerID en double)   : {doublons_id}\")\n",
    "df = df.drop_duplicates()\n",
    "df = df.drop_duplicates(subset=\"customerID\", keep=\"first\")\n",
    "\n",
    "# 3. Standardisation des noms de colonnes\n",
    "df.columns = (\n",
    "    df.columns\n",
    "    .str.strip()\n",
    "    .str.lower()\n",
    "    .str.replace(\" \", \"_\")\n",
    "    .str.replace(r\"[^a-z0-9_]\", \"\", regex=True)\n",
    ")\n",
    "\n",
    "print(\"\\nNoms de colonnes apres standardisation :\")\n",
    "print(list(df.columns))\n",
    "print(f\"\\nLignes apres nettoyage : {len(df)}\")\n",
    "\n",
    "# 4. Sauvegarde du dataset nettoye dans le dossier 'data'\n",
    "os.makedirs(\"C:/Users/starinfo/Desktop/projet_system/data\", exist_ok=True)\n",
    "df.to_csv(\"C:/Users/starinfo/Desktop/projet_system/data/telco_churn_cleaned.csv\", index=False)\n",
    "print(\"\\nFichier nettoye sauvegarde : C:/Users/starinfo/Desktop/projet_system/data/telco_churn_cleaned.csv\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "32617f11-f272-4e84-88ae-f40bffb55bcb",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

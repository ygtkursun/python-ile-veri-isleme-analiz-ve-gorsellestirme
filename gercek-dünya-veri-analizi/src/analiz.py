from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw" / "gapminder.csv"
CLEAN_PATH = ROOT / "data" / "processed" / "gapminder_temiz.csv"
GRAPH_DIR = ROOT / "outputs" / "graphs"
TABLE_DIR = ROOT / "outputs" / "tables"
GRAPH_DIR.mkdir(parents=True, exist_ok=True)
TABLE_DIR.mkdir(parents=True, exist_ok=True)

if not RAW_PATH.exists():
    raise FileNotFoundError(f"Veri dosyasi bulunamadi: {RAW_PATH}")
df = pd.read_csv(RAW_PATH)
required = ["country", "continent", "year", "lifeExp", "pop", "gdpPercap", "iso_alpha", "iso_num"]
missing_columns = [c for c in required if c not in df.columns]
if missing_columns:
    raise ValueError(f"Eksik sutun(lar): {missing_columns}")

print("ILK VERI SETI BOYUTU:", df.shape)
print("VERI TIPLERI:\n", df.dtypes)
print("EKSIK DEGER SAYILARI:\n", df.isna().sum())
print("TAMAMEN AYNI TEKRAR EDEN SATIR:", int(df.duplicated().sum()))
print("AYNI ULKE-YIL TEKRARI:", int(df.duplicated(subset=["country", "year"]).sum()))

for col in ["country", "continent", "iso_alpha"]:
    df[col] = df[col].astype("string").str.strip()

for col in ["year", "lifeExp", "pop", "gdpPercap", "iso_num"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.drop_duplicates(subset=["country", "year"], keep="first").copy()

for col in ["lifeExp", "pop", "gdpPercap"]:
    if df[col].isna().any():
        df[col] = df[col].fillna(df[col].median())

valid_mask = (
    df["country"].notna() & df["continent"].notna() &
    df["year"].notna() & df["lifeExp"].gt(0) &
    df["pop"].gt(0) & df["gdpPercap"].gt(0)
)
df = df.loc[valid_mask].copy()
df["year"] = df["year"].astype(int)
df["pop"] = df["pop"].round().astype("int64")
df["iso_num"] = df["iso_num"].astype("Int64")

df["population_millions"] = df["pop"] / 1_000_000
df["estimated_gdp_billion"] = (df["gdpPercap"] * df["pop"]) / 1_000_000_000
df["gdp_group"] = pd.qcut(
    df["gdpPercap"], q=4,
    labels=["Dusuk", "Orta-Dusuk", "Orta-Yuksek", "Yuksek"]
)
df.to_csv(CLEAN_PATH, index=False)

num_cols = ["lifeExp", "pop", "gdpPercap"]
stats = df[num_cols].agg(["mean", "median", "std", "min", "max"]).T
stats.to_csv(TABLE_DIR / "temel_istatistikler.csv")
print("\nTEMEL ISTATISTIKLER:\n", stats.round(2))

first_year = int(df["year"].min())
last_year = int(df["year"].max())
annual = df.groupby("year").agg(
    ortalama_yasam_beklentisi=("lifeExp", "mean"),
    ortalama_gsyh_kisi_basi=("gdpPercap", "mean"),
    toplam_nufus=("pop", "sum")
).reset_index()
annual.to_csv(TABLE_DIR / "yillara_gore_ozet.csv", index=False)

latest = df[df["year"] == last_year].copy()
continent_summary = latest.groupby("continent").agg(
    ulke_sayisi=("country", "nunique"),
    ortalama_yasam_beklentisi=("lifeExp", "mean"),
    ortalama_gsyh_kisi_basi=("gdpPercap", "mean"),
    toplam_nufus=("pop", "sum")
).sort_values("ortalama_yasam_beklentisi", ascending=False)
continent_summary.to_csv(TABLE_DIR / f"kita_ozeti_{last_year}.csv")

life_first = float(annual.loc[annual.year == first_year, "ortalama_yasam_beklentisi"].iloc[0])
life_last = float(annual.loc[annual.year == last_year, "ortalama_yasam_beklentisi"].iloc[0])
life_change = life_last - life_first

life_high_continent = continent_summary["ortalama_yasam_beklentisi"].idxmax()
life_low_continent = continent_summary["ortalama_yasam_beklentisi"].idxmin()

gdp_high_continent = continent_summary["ortalama_gsyh_kisi_basi"].idxmax()
gdp_low_continent = continent_summary["ortalama_gsyh_kisi_basi"].idxmin()

pearson_r = float(np.corrcoef(latest["gdpPercap"], latest["lifeExp"])[0, 1])

top_population = latest.nlargest(10, "pop")[
    ["country", "continent", "pop", "lifeExp", "gdpPercap"]
].copy()
top_population.to_csv(TABLE_DIR / f"en_yuksek_nufuslu_10_ulke_{last_year}.csv", index=False)

pivot_life = df[df["year"].isin([first_year, last_year])].pivot(
    index=["country", "continent"], columns="year", values="lifeExp"
).dropna()
pivot_life["yasam_beklentisi_artisi"] = pivot_life[last_year] - pivot_life[first_year]
top_life_gain = pivot_life.sort_values("yasam_beklentisi_artisi", ascending=False).head(10).reset_index()
top_life_gain.to_csv(TABLE_DIR / f"yasam_beklentisi_artisi_ulkeler_{first_year}_{last_year}.csv", index=False)

continent_population = latest.groupby("continent")["pop"].sum().sort_values(ascending=False)
continent_share = (continent_population / continent_population.sum() * 100).rename("nufus_payi_yuzde")
continent_share.to_csv(TABLE_DIR / f"kita_nufus_paylari_{last_year}.csv")

filtered = latest[(latest["lifeExp"] >= 75) & (latest["gdpPercap"] >= 20000)].sort_values(
    "gdpPercap", ascending=False
)
filtered[["country", "continent", "lifeExp", "gdpPercap"]].to_csv(
    TABLE_DIR / f"yuksek_yasam_ve_gsyh_{last_year}.csv", index=False
)

print("\nARASTIRMA SORULARI VE CEVAPLARI")
print(f"1) Ortalama yasam beklentisi {first_year}: {life_first:.2f} yil; {last_year}: {life_last:.2f} yil; degisim: +{life_change:.2f} yil.")
print(f"2) {last_year} yasam beklentisi en yuksek kita: {life_high_continent} ({continent_summary.loc[life_high_continent, 'ortalama_yasam_beklentisi']:.2f} yil); en dusuk: {life_low_continent} ({continent_summary.loc[life_low_continent, 'ortalama_yasam_beklentisi']:.2f} yil).")
print(f"3) {last_year} kisi basi GSYH ortalamasi en yuksek kita: {gdp_high_continent} ({continent_summary.loc[gdp_high_continent, 'ortalama_gsyh_kisi_basi']:.2f}); en dusuk: {gdp_low_continent} ({continent_summary.loc[gdp_low_continent, 'ortalama_gsyh_kisi_basi']:.2f}).")
print(f"4) GSYH kisi basi ile yasam beklentisi Pearson korelasyonu: r={pearson_r:.3f}.")
print(f"5) {last_year} en yuksek nufuslu ilk uc ulke: {', '.join(top_population.head(3)['country'].tolist())}.")
print(f"6) {first_year}-{last_year} arasinda yasam beklentisi en cok artan ulke: {top_life_gain.iloc[0]['country']} (+{top_life_gain.iloc[0]['yasam_beklentisi_artisi']:.2f} yil).")
print(f"7) {last_year} kiteler arasinda veri seti nufusunun en buyuk payi: {continent_share.idxmax()} (%{continent_share.max():.1f}).")

plt.rcParams.update({"figure.figsize": (9, 5.5), "axes.titlesize": 13, "axes.labelsize": 10})

fig, ax = plt.subplots()
ax.plot(annual["year"], annual["ortalama_yasam_beklentisi"], marker="o", linewidth=2)
ax.set_title("Dunya Ulkelerinde Ortalama Yasam Beklentisi")
ax.set_xlabel("Yil")
ax.set_ylabel("Ortalama yasam beklentisi (yil)")
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig(GRAPH_DIR / "01_yillara_gore_yasam_beklentisi.png", dpi=170)
plt.close(fig)

cont_life = continent_summary["ortalama_yasam_beklentisi"].sort_values()
fig, ax = plt.subplots()
ax.bar(cont_life.index, cont_life.values)
ax.set_title(f"Kitalara Gore Ortalama Yasam Beklentisi ({last_year})")
ax.set_xlabel("Kita")
ax.set_ylabel("Ortalama yasam beklentisi (yil)")
ax.grid(axis="y", alpha=0.3)
fig.tight_layout()
fig.savefig(GRAPH_DIR / "02_kitalara_gore_yasam_beklentisi.png", dpi=170)
plt.close(fig)

fig, ax = plt.subplots()
for continent, part in latest.groupby("continent"):
    ax.scatter(part["gdpPercap"], part["lifeExp"], s=np.sqrt(part["pop"]) / 18,
               alpha=0.7, label=continent)
ax.set_xscale("log")
ax.set_title(f"Kisi Basi GSYH ve Yasam Beklentisi ({last_year})")
ax.set_xlabel("Kisi basi GSYH (verideki fiyat birimi, logaritmik eksen)")
ax.set_ylabel("Yasam beklentisi (yil)")
ax.grid(True, which="both", alpha=0.25)
ax.legend(title="Kita", fontsize=8)
ax.text(0.03, 0.96, f"Pearson r = {pearson_r:.2f}", transform=ax.transAxes, va="top",
        bbox={"facecolor": "white", "alpha": 0.8, "edgecolor": "gray"})
fig.tight_layout()
fig.savefig(GRAPH_DIR / "03_gsyh_yasam_beklentisi_scatter.png", dpi=170)
plt.close(fig)

fig, ax = plt.subplots()
ax.hist(latest["lifeExp"], bins=14, edgecolor="black", alpha=0.8)
ax.set_title(f"Ulkelerin Yasam Beklentisi Dagilimi ({last_year})")
ax.set_xlabel("Yasam beklentisi (yil)")
ax.set_ylabel("Ulke sayisi")
ax.grid(axis="y", alpha=0.25)
fig.tight_layout()
fig.savefig(GRAPH_DIR / "04_yasam_beklentisi_histogram.png", dpi=170)
plt.close(fig)

top_plot = top_population.sort_values("pop")
fig, ax = plt.subplots(figsize=(9, 6))
ax.barh(top_plot["country"], top_plot["pop"] / 1_000_000)
ax.set_title(f"Nufusu En Yuksek 10 Ulke ({last_year})")
ax.set_xlabel("Nufus (milyon kisi)")
ax.set_ylabel("Ulke")
ax.grid(axis="x", alpha=0.25)
fig.tight_layout()
fig.savefig(GRAPH_DIR / "05_en_yuksek_nufuslu_ulkeler.png", dpi=170)
plt.close(fig)

fig, ax = plt.subplots(figsize=(7.5, 6))
ax.pie(continent_population.values, labels=continent_population.index, autopct="%1.1f%%",
       startangle=90, pctdistance=0.78)
ax.set_title(f"Kitalarin Veri Setindeki Nufus Payi ({last_year})")
fig.tight_layout()
fig.savefig(GRAPH_DIR / "06_kitalara_gore_nufus_payi.png", dpi=170)
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 5.5))
box_data = [latest.loc[latest["continent"] == c, "gdpPercap"].values
            for c in ["Africa", "Americas", "Asia", "Europe", "Oceania"]]
ax.boxplot(box_data, tick_labels=["Africa", "Americas", "Asia", "Europe", "Oceania"], showfliers=True)
ax.set_yscale("log")
ax.set_title(f"Kitalara Gore Kisi Basi GSYH Dagilimi ({last_year})")
ax.set_xlabel("Kita")
ax.set_ylabel("Kisi basi GSYH (logaritmik eksen)")
ax.grid(axis="y", which="both", alpha=0.25)
fig.tight_layout()
fig.savefig(GRAPH_DIR / "07_kitalara_gore_gsyh_kutu_grafigi.png", dpi=170)
plt.close(fig)

print("\nTemiz veri kaydedildi:", CLEAN_PATH)
print("Grafikler kaydedildi:", GRAPH_DIR)
print("Tablolar kaydedildi:", TABLE_DIR)
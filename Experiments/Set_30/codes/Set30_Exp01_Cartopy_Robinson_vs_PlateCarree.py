# SET 30 - EXPERIMENT 1
# Aim: Plot earthquake events on a world map in Robinson and PlateCarree projections
#      with Cartopy, marker size = Magnitude and colour = Depth_km.
import pandas as pd
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature

df = pd.DataFrame({
    "Event_ID": ["EQ1","EQ2","EQ3","EQ4","EQ5","EQ6"],
    "Region": ["Himalaya","Andaman","Japan","Indonesia","Chile","Turkey"],
    "Latitude": [30.5,12.2,36.1,-6.5,-33.0,38.4],
    "Longitude": [79.1,93.0,140.2,105.4,-71.6,37.2],
    "Depth_km": [10,35,60,120,25,15],
    "Magnitude": [5.4,6.1,6.8,5.9,7.2,5.6]
})

fig = plt.figure(figsize=(14, 5.5))
for i, (proj, title) in enumerate([
    (ccrs.Robinson(), "Robinson Projection"),
    (ccrs.PlateCarree(), "PlateCarree Projection")
], start=1):
    ax = fig.add_subplot(1, 2, i, projection=proj)
    ax.set_global()
    ax.add_feature(cfeature.LAND, facecolor="#f0f0f0")
    ax.add_feature(cfeature.OCEAN, facecolor="#e6f2ff")
    ax.coastlines(linewidth=0.6)
    sc = ax.scatter(
        df["Longitude"], df["Latitude"],
        s=(df["Magnitude"] ** 2) * 5,
        c=df["Depth_km"], cmap="viridis_r",
        edgecolor="black", alpha=0.85,
        transform=ccrs.PlateCarree(), zorder=4
    )
    for _, row in df.iterrows():
        ax.text(row["Longitude"] + 3, row["Latitude"] + 2, row["Event_ID"],
                fontsize=8, transform=ccrs.PlateCarree(), zorder=5)
    ax.set_title(title)

cbar = fig.colorbar(sc, ax=fig.axes, orientation="horizontal", fraction=0.05, pad=0.08)
cbar.set_label("Depth (km)")
fig.suptitle("Global Earthquake Events: Robinson vs PlateCarree", y=0.98)
plt.show()

print(df[["Event_ID", "Region", "Latitude", "Longitude", "Magnitude", "Depth_km"]].to_string(index=False))

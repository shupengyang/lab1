import geopandas as gpd
import shapely
from shapely.geometry import Point

# 创建一个简单的地理数据集
d = {
    'name': ['Beijing', 'Shanghai'], 
    'geometry': [Point(116.4074, 39.9042), Point(121.4737, 31.2304)]
}
gdf = gpd.GeoDataFrame(d, crs="EPSG:4326")

print("==================================================")
print("GeoPandas 版本:", gpd.__version__)
print("Shapely 版本:", shapely.__version__)
print("地理要素投影:", gdf.crs)
print("--------------------------------------------------")
print(gdf)
print("==================================================")

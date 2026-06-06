# GIS Platform Project - 项目骨架与开发环境说明

本仓库是为 GIS 全栈系统设计的项目骨架，集成了前端地图渲染、空间数据清洗和后端业务处理模块。

## 1. 目录结构与分工
```text
lab1/
├── frontend/               # 前端展示层 (Vue 3 + Vite + Leaflet)
│   ├── src/
│   │   ├── components/     # GIS 地图与图表组件 (LeafletMap.vue)
│   │   └── App.vue
│   └── package.json
├── data-processing/        # 空间数据分析层 (Python + GeoPandas)
│   ├── .venv/              # 独立的 Python 虚拟环境
│   ├── test_spatial.py     # 空间数据读写与空间拓扑分析脚本
│   └── requirements.txt    # 依赖包说明 (geopandas, shapely等)
├── backend/                # 业务逻辑服务层 (Java 21 + Spring Boot + Maven)
│   └── pom.xml             # Maven 依赖与项目配置文件
├── docker/                 # 容器化部署 (PostGIS + pgAdmin)
├── scripts/                # 脚本目录
│   └── env_check.py        # 环境一键自检脚本
└── README.md               # 项目总体架构与说明文档
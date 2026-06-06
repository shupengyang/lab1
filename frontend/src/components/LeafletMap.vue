<template>
  <!-- 使用类名代替 ID 选择器，防止多实例冲突 -->
  <div class="map-container" ref="mapContainer"></div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'

// 💡 修复 Leaflet 默认 Marker 图标在 Vite 打包部署时不显示的经典 Bug
import markerIcon2x from 'leaflet/dist/images/marker-icon-2x.png'
import markerIcon from 'leaflet/dist/images/marker-icon.png'
import markerShadow from 'leaflet/dist/images/marker-shadow.png'

delete L.Icon.Default.prototype._getIconUrl
L.Icon.Default.mergeOptions({
  iconRetinaUrl: markerIcon2x,
  iconUrl: markerIcon,
  shadowUrl: markerShadow,
})

// 提取配置项为 Props，提升组件的复用性
const props = defineProps({
  center: {
    type: Array,
    default: () => [39.9042, 116.4074], // 默认北京中心点
  },
  zoom: {
    type: Number,
    default: 12,
  },
  tileUrl: {
    type: String,
    default: 'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',
  },
  popupText: {
    type: String,
    default: '<b>北京</b><br>GIS全栈开发实验 - AI 辅助生成',
  }
})

// 定义 emits，用于向父组件传递地图就绪事件和实例
const emit = defineEmits(['map-ready'])

// 地图 DOM 引用
const mapContainer = ref(null)
let map = null

onMounted(() => {
  if (!mapContainer.value) return

  // 1. 初始化地图并挂载到 DOM
  map = L.map(mapContainer.value).setView(props.center, props.zoom)

  // 2. 添加瓦片底图图层
  L.tileLayer(props.tileUrl, {
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    maxZoom: 19,
  }).addTo(map)

  // 3. 添加 Marker 标记并绑定弹出窗
  L.marker(props.center)
    .addTo(map)
    .bindPopup(props.popupText)
    .openPopup()
  //新增：添加上海标记点并绑定弹出窗
  L.marker([31.2304, 121.4737])
    .addTo(map)
    .bindPopup('<b>上海</b><br>GIS全栈开发实验 - 功能分支修改')

  // 4. 触发就绪事件，将地图实例回传给父组件
  emit('map-ready', map)
})

onUnmounted(() => {
  // 5. 组件销毁时正确释放地图实例，防止内存泄漏
  if (map) {
    map.remove()
    map = null
  }
})

// 主动暴露地图实例，方便父组件通过 ref 直接调用其 API（例如 map.flyTo）
defineExpose({
  getMapInstance: () => map
})
</script>

<style scoped>
.map-container {
  width: 100%;
  height: 500px;
  border-radius: 8px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.15);
  z-index: 0;
}
</style>

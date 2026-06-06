<template>
  <div class="app-container">
    <header class="app-header">
      <h1>🌍 GIS全栈开发 - Leaflet地图组件</h1>
    </header>
    <main class="app-main">
      <LeafletMap />
    </main>
  </div>
</template>

<script setup>
import LeafletMap from './components/LeafletMap.vue'
</script>

<style>
body {
  margin: 0;
  background-color: #f5f7fa;
  font-family: Avenir, Helvetica, Arial, sans-serif;
}

.app-container {
  display: flex;
  flex-direction: column;
  height: 100vh;
}

.app-header {
  background-color: #2c3e50;
  color: white;
  padding: 10px 20px;
  text-align: center;
}

.app-main {
  flex: 1;
  padding: 20px;
}
</style>
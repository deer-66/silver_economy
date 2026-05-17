<template>
  <div id="app">
    <router-view />
    <TabBar v-if="showTabBar" />
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import TabBar from './components/TabBar.vue'

const route = useRoute()

const showTabBar = computed(() => {
  const tabBarPages = ['/', '/category', '/cart', '/profile']
  return tabBarPages.includes(route.path)
})
</script>

<style>
#app {
  max-width: 750px;
  margin: 0 auto;
  min-height: 100vh;
  background: #F8F8F8;
  position: relative;
}
</style>

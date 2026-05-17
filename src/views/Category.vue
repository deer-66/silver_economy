<template>
  <div class="page-container category-container">
    <div class="header">
      <input
        class="search-input"
        type="text"
        v-model="searchKeyword"
        placeholder="搜索商品"
        @keyup.enter="handleSearch"
      />
    </div>

    <div class="main-content">
      <div class="left-sidebar">
        <div
          class="category-item"
          :class="{ active: currentCategory === index }"
          v-for="(category, index) in categories"
          :key="category.id"
          @click="selectCategory(index)"
        >
          <span class="category-name">{{ category.name }}</span>
        </div>
      </div>

      <div class="right-content">
        <div class="subcategory" v-if="currentSubCategories.length > 0">
          <div class="subcategory-title">子分类</div>
          <div class="subcategory-grid">
            <div
              class="subcategory-item"
              v-for="sub in currentSubCategories"
              :key="sub.id"
              @click="goToList(sub)"
            >
              <div class="subcategory-icon" :style="{ background: sub.bgColor }" v-html="sub.svgIcon"></div>
              <span class="subcategory-name">{{ sub.name }}</span>
            </div>
          </div>
        </div>

        <div class="product-section">
          <div class="section-header">
            <span class="section-title">热门商品</span>
          </div>
          <div class="product-list">
            <div
              class="product-item"
              v-for="product in currentProducts"
              :key="product.id"
              @click="goToProduct(product)"
            >
              <div class="product-image" :style="{ background: product.gradient }" v-html="product.placeholderIcon"></div>
              <div class="product-info">
                <span class="product-name">{{ product.name }}</span>
                <span class="product-desc">{{ product.desc }}</span>
                <div class="product-bottom">
                  <span class="product-price">¥{{ product.price }}</span>
                  <button class="add-btn" @click.stop="addToCart(product)">加购</button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useStore } from '../store'

const router = useRouter()
const store = useStore()

const searchKeyword = ref('')
const currentCategory = ref(0)

const categories = ref([
  { id: 1, name: '健康养生' },
  { id: 2, name: '营养保健' },
  { id: 3, name: '智能穿戴' },
  { id: 4, name: '生活照料' },
  { id: 5, name: '康复辅助' },
  { id: 6, name: '居家养老' },
  { id: 7, name: '医疗辅助' },
  { id: 8, name: '出行辅助' }
])

const subCategories = ref({
  1: [
    { id: 11, name: '养生茶饮', bgColor: '#E8F5E9', svgIcon: `<svg viewBox="0 0 32 32" fill="#4CAF50"><path d="M6 8h20l-2 12H8L6 8zm-2 0h24l-3 14H7L4 8z"/><circle cx="12" cy="26" r="2"/><circle cx="20" cy="26" r="2"/></svg>` },
    { id: 12, name: '滋补膏方', bgColor: '#FFF3E0', svgIcon: `<svg viewBox="0 0 32 32" fill="#FF9800"><ellipse cx="16" cy="16" rx="10" ry="12"/><rect x="12" y="6" width="8" height="4" rx="2"/></svg>` },
    { id: 13, name: '养生食材', bgColor: '#F3E5F5', svgIcon: `<svg viewBox="0 0 32 32" fill="#9C27B0"><path d="M16 4c-4 0-8 4-8 10 0 4 2 7 5 9l3 5 3-5c3-2 5-5 5-9C24 8 20 4 16 4z"/></svg>` }
  ],
  2: [
    { id: 21, name: '蛋白质粉', bgColor: '#E3F2FD', svgIcon: `<svg viewBox="0 0 32 32" fill="#2196F3"><ellipse cx="16" cy="16" rx="6" ry="10"/><ellipse cx="16" cy="16" rx="10" ry="6"/></svg>` },
    { id: 22, name: '钙片', bgColor: '#E0F2F1', svgIcon: `<svg viewBox="0 0 32 32" fill="#009688"><rect x="8" y="10" width="16" height="12" rx="6"/><rect x="10" y="8" width="12" height="4" rx="2"/></svg>` },
    { id: 23, name: '维生素', bgColor: '#FFF8E1', svgIcon: `<svg viewBox="0 0 32 32" fill="#FFC107"><circle cx="16" cy="16" r="8"/><circle cx="16" cy="16" r="4" fill="#FFF"/></svg>` }
  ],
  3: [
    { id: 31, name: '智能手环', bgColor: '#E8EAF6', svgIcon: `<svg viewBox="0 0 32 32" fill="#3F51B5"><rect x="10" y="4" width="12" height="24" rx="3"/><rect x="13" y="9" width="6" height="8" rx="1" fill="#C5CAE9"/></svg>` },
    { id: 32, name: '智能手表', bgColor: '#ECEFF1', svgIcon: `<svg viewBox="0 0 32 32" fill="#607D8B"><rect x="6" y="6" width="20" height="20" rx="4"/><rect x="10" y="10" width="12" height="12" rx="2" fill="#CFD8DC"/></svg>` },
    { id: 33, name: '健康监测', bgColor: '#E0F7FA', svgIcon: `<svg viewBox="0 0 32 32" fill="#00BCD4"><rect x="6" y="8" width="20" height="16" rx="2"/><path d="M8 16h4l2-4 4 8 2-4h4" stroke="#FFF" stroke-width="2" fill="none"/></svg>` }
  ],
  4: [
    { id: 41, name: '护理用品', bgColor: '#FCE4EC', svgIcon: `<svg viewBox="0 0 32 32" fill="#E91E63"><rect x="6" y="8" width="20" height="16" rx="2"/><path d="M12 12h8M12 16h8" stroke="#FFF" stroke-width="2"/></svg>` },
    { id: 42, name: '生活辅助', bgColor: '#FFF3E0', svgIcon: `<svg viewBox="0 0 32 32" fill="#FF9800"><circle cx="16" cy="16" r="8"/><path d="M12 16h8M16 12v8" stroke="#FFF" stroke-width="2"/></svg>` },
    { id: 43, name: '卫浴安全', bgColor: '#E8F5E9', svgIcon: `<svg viewBox="0 0 32 32" fill="#4CAF50"><rect x="4" y="12" width="24" height="8" rx="2"/><rect x="6" y="8" width="4" height="4"/><rect x="22" y="8" width="4" height="4"/></svg>` }
  ]
})

const products = ref([
  { id: 1, categoryId: 1, name: '枸杞菊花茶', desc: '清肝明目适合老人', price: 68, gradient: 'linear-gradient(135deg, #56ab2f 0%, #a8e063 100%)', placeholderIcon: `<svg viewBox="0 0 40 40" fill="rgba(255,255,255,0.9)"><ellipse cx="20" cy="20" rx="12" ry="16"/><path d="M12 20h16" stroke="rgba(0,0,0,0.2)" stroke-width="2"/></svg>` },
  { id: 2, categoryId: 1, name: '冬虫夏草', desc: '高端滋补品', price: 2999, gradient: 'linear-gradient(135deg, #f7971e 0%, #ffd200 100%)', placeholderIcon: `<svg viewBox="0 0 40 40" fill="rgba(255,255,255,0.9)"><rect x="8" y="10" width="24" height="20" rx="3"/><path d="M8 16h24" stroke="rgba(0,0,0,0.2)" stroke-width="2"/></svg>` },
  { id: 3, categoryId: 2, name: '蛋白质粉', desc: '增强免疫力', price: 268, gradient: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)', placeholderIcon: `<svg viewBox="0 0 40 40" fill="rgba(255,255,255,0.9)"><ellipse cx="20" cy="20" rx="8" ry="14"/><rect x="14" y="6" width="12" height="6" rx="2"/></svg>` },
  { id: 4, categoryId: 3, name: '健康手环', desc: '心率血压监测', price: 299, gradient: 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)', placeholderIcon: `<svg viewBox="0 0 40 40" fill="rgba(255,255,255,0.9)"><rect x="12" y="4" width="16" height="32" rx="4"/><rect x="15" y="10" width="10" height="14" rx="2" fill="rgba(255,255,255,0.3)"/></svg>` },
  { id: 5, categoryId: 4, name: '防滑拖鞋', desc: '浴室安全防滑', price: 89, gradient: 'linear-gradient(135deg, #00c6fb 0%, #005bea 100%)', placeholderIcon: `<svg viewBox="0 0 40 40" fill="rgba(255,255,255,0.9)"><path d="M8 20c0-4 4-8 12-8s12 4 12 8v4H8v-4z"/><path d="M10 24h20v4H10z"/></svg>` }
])

const currentSubCategories = computed(() => {
  const catId = categories.value[currentCategory.value].id
  return subCategories.value[catId] || []
})

const currentProducts = computed(() => {
  const catId = categories.value[currentCategory.value].id
  return products.value.filter(p => p.categoryId === catId)
})

const selectCategory = (index) => {
  currentCategory.value = index
}

const handleSearch = () => {
  if (!searchKeyword.value.trim()) {
    return
  }
  uni.showToast({ title: '搜索功能开发中', icon: 'none' })
}

const goToList = (sub) => {
  uni.showToast({ title: '商品列表开发中', icon: 'none' })
}

const goToProduct = (product) => {
  uni.showToast({ title: '商品详情开发中', icon: 'none' })
}

const addToCart = (product) => {
  store.addToCart(product)
  uni.showToast({ title: '已加入购物车', icon: 'success' })
}
</script>

<style lang="scss" scoped>
.category-container {
  height: 100vh;
  display: flex;
  flex-direction: column;
  background: #F8F8F8;
}

.header {
  padding: 8px 12px;
  background: #FFFFFF;
}

.search-input {
  width: 100%;
  height: 36px;
  background: #F5F5F5;
  border-radius: 18px;
  padding: 0 12px;
  font-size: 16px;
}

.main-content {
  flex: 1;
  display: flex;
  overflow: hidden;
}

.left-sidebar {
  width: 90px;
  overflow-y: auto;
  background: #F5F5F5;

  &::-webkit-scrollbar {
    display: none;
  }
}

.category-item {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 50px;
  background: #F5F5F5;
  border-left: 3px solid transparent;
}

.category-item.active {
  background: #FFFFFF;
  border-left-color: #E64D00;
}

.category-name {
  font-size: 15px;
  color: #333333;
}

.right-content {
  flex: 1;
  overflow-y: auto;
  padding: 12px;

  &::-webkit-scrollbar {
    display: none;
  }
}

.subcategory {
  margin-bottom: 16px;
}

.subcategory-title {
  font-size: 16px;
  font-weight: bold;
  color: #333333;
  margin-bottom: 10px;
}

.subcategory-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
}

.subcategory-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.subcategory-icon {
  width: 40px;
  height: 40px;
  border-radius: 4px;
  margin-bottom: 4px;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

.subcategory-icon :deep(svg) {
  width: 28px;
  height: 28px;
}

.subcategory-name {
  font-size: 12px;
  color: #666666;
}

.section-header {
  margin-bottom: 10px;
}

.section-title {
  font-size: 16px;
  font-weight: bold;
  color: #333333;
}

.product-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.product-item {
  display: flex;
  background: #FFFFFF;
  border-radius: 6px;
  padding: 8px;
}

.product-image {
  width: 90px;
  height: 90px;
  border-radius: 4px;
  margin-right: 8px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.product-image :deep(svg) {
  width: 48px;
  height: 48px;
}

.product-info {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.product-name {
  font-size: 16px;
  font-weight: bold;
  color: #333333;
  margin-bottom: 4px;
}

.product-desc {
  font-size: 13px;
  color: #666666;
  margin-bottom: auto;
}

.product-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 8px;
}

.product-price {
  font-size: 18px;
  font-weight: bold;
  color: #E64D00;
}

.add-btn {
  padding: 6px 14px;
  background: #E64D00;
  color: #FFFFFF;
  font-size: 14px;
  border-radius: 12px;
}
</style>

<template>
  <div class="page-container home-container">
    <div class="header">
      <div class="search-bar" @click="goToSearch">
        <img class="search-icon" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=search%20magnifying%20glass%20icon%2C%20flat%20design%2C%20orange%20color%2C%20white%20background&image_size=square_hd" alt="搜索" />
        <span class="search-placeholder">搜索商品</span>
      </div>
      <button class="voice-btn" @click="toggleVoice">
        <img class="voice-icon-img" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=microphone%20voice%20recording%20icon%2C%20flat%20design%2C%20orange%20color%2C%20white%20background&image_size=square_hd" alt="语音" />
      </button>
    </div>

    <div class="content">
      <div class="banner-section">
        <div class="banner-swiper">
          <div
            class="banner-slide"
            v-for="(banner, index) in banners"
            :key="index"
            v-show="currentBanner === index"
          >
            <img class="banner-img" :src="banner.image" :alt="banner.text" />
            <div class="banner-overlay" :style="{ background: banner.color }">
              <span class="banner-text">{{ banner.text }}</span>
            </div>
          </div>
          <div class="banner-dots">
            <span
              class="dot"
              v-for="(banner, index) in banners"
              :key="index"
              :class="{ active: currentBanner === index }"
            ></span>
          </div>
        </div>
      </div>

      <div class="category-grid">
        <div
          class="category-item"
          v-for="category in categories"
          :key="category.id"
          @click="goToCategory(category)"
        >
          <div class="category-icon-wrapper" :style="{ background: category.bgColor }">
            <img class="category-img" :src="category.image" :alt="category.name" />
          </div>
          <span class="category-name">{{ category.name }}</span>
        </div>
      </div>

      <div class="health-tips" v-if="healthData">
        <div class="tips-header">
          <span class="tips-title">
            <img class="health-icon-img" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=health%20data%20dashboard%20icon%2C%20flat%20design%2C%20white%20color&image_size=square_hd" alt="健康数据" />
            健康数据
          </span>
          <span class="tips-more" @click="goToHealth">查看详情 ›</span>
        </div>
        <div class="tips-content">
          <div class="tip-item">
            <span class="tip-value">{{ healthData.steps || 0 }}</span>
            <span class="tip-label">步数</span>
          </div>
          <div class="tip-item">
            <span class="tip-value">{{ healthData.heartRate || '--' }}</span>
            <span class="tip-label">心率</span>
          </div>
          <div class="tip-item">
            <span class="tip-value">{{ healthData.bloodPressure || '--' }}</span>
            <span class="tip-label">血压</span>
          </div>
          <div class="tip-item">
            <span class="tip-value">{{ healthData.sleepHours || '--' }}</span>
            <span class="tip-label">睡眠(h)</span>
          </div>
        </div>
      </div>

      <div class="section">
        <div class="section-header">
          <span class="section-title">
            <img class="section-icon-img" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=hot%20trending%20flame%20icon%2C%20flat%20design%2C%20orange%20color&image_size=square_hd" alt="热门" />
            热门推荐
          </span>
          <span class="section-more" @click="goToProductList('hot')">更多</span>
        </div>
        <div class="product-grid">
          <div
            class="product-card"
            v-for="product in hotProducts"
            :key="product.id"
            @click="goToProduct(product)"
          >
            <div class="product-image-wrapper">
              <img class="product-img" :src="product.image" :alt="product.name" />
            </div>
            <div class="product-info">
              <span class="product-name">{{ product.name }}</span>
              <span class="product-desc">{{ product.desc }}</span>
              <div class="product-bottom">
                <span class="product-price">¥{{ product.price }}</span>
                <button class="add-cart-btn" @click.stop="addToCart(product)">
                  加购
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="section">
        <div class="section-header">
          <span class="section-title">
            <img class="section-icon-img" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=health%20herbal%20wellness%20icon%2C%20flat%20design%2C%20green%20color&image_size=square_hd" alt="健康养生" />
            健康养生
          </span>
          <span class="section-more" @click="goToProductList('health')">更多</span>
        </div>
        <div class="product-scroll">
          <div
            class="product-scroll-item"
            v-for="product in healthProducts"
            :key="product.id"
            @click="goToProduct(product)"
          >
            <div class="scroll-product-image">
              <img class="scroll-product-img" :src="product.image" :alt="product.name" />
            </div>
            <span class="scroll-product-name">{{ product.name }}</span>
            <span class="scroll-product-price">¥{{ product.price }}</span>
          </div>
        </div>
      </div>

      <div class="section">
        <div class="section-header">
          <span class="section-title">
            <img class="section-icon-img" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20wearable%20watch%20icon%2C%20flat%20design%2C%20blue%20color&image_size=square_hd" alt="智能穿戴" />
            智能穿戴
          </span>
          <span class="section-more" @click="goToProductList('wearable')">更多</span>
        </div>
        <div class="product-scroll">
          <div
            class="product-scroll-item"
            v-for="product in wearableProducts"
            :key="product.id"
            @click="goToProduct(product)"
          >
            <div class="scroll-product-image">
              <img class="scroll-product-img" :src="product.image" :alt="product.name" />
            </div>
            <span class="scroll-product-name">{{ product.name }}</span>
            <span class="scroll-product-price">¥{{ product.price }}</span>
          </div>
        </div>
      </div>

      <div class="section">
        <div class="section-header">
          <span class="section-title">
            <img class="section-icon-img" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=home%20daily%20life%20care%20icon%2C%20flat%20design%2C%20warm%20orange%20color&image_size=square_hd" alt="生活照料" />
            生活照料
          </span>
          <span class="section-more" @click="goToProductList('life')">更多</span>
        </div>
        <div class="product-scroll">
          <div
            class="product-scroll-item"
            v-for="product in lifeProducts"
            :key="product.id"
            @click="goToProduct(product)"
          >
            <div class="scroll-product-image">
              <img class="scroll-product-img" :src="product.image" :alt="product.name" />
            </div>
            <span class="scroll-product-name">{{ product.name }}</span>
            <span class="scroll-product-price">¥{{ product.price }}</span>
          </div>
        </div>
      </div>

      <div class="iot-section">
        <div class="iot-header">
          <span class="iot-title">
            <img class="section-icon-img" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=IoT%20smart%20device%20connection%20icon%2C%20flat%20design%2C%20blue%20color&image_size=square_hd" alt="智能设备" />
            智能设备互联
          </span>
        </div>
        <div class="iot-devices">
          <div
            class="iot-device"
            v-for="device in iotDevices"
            :key="device.id"
            @click="connectDevice(device)"
          >
            <img class="device-img" :src="device.image" :alt="device.name" />
            <span class="device-name">{{ device.name }}</span>
            <span class="device-status" :class="{ connected: device.connected }">
              {{ device.connected ? '已连接' : '点击连接' }}
            </span>
          </div>
        </div>
      </div>

      <div class="bottom-tip">
        <span>— 已经到底了 —</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { useStore } from '../store'

const router = useRouter()
const store = useStore()

const banners = ref([
  { text: '银龄优选 健康相伴', color: 'linear-gradient(135deg, #E64D00, #FF6B2C)', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=elderly%20people%20enjoying%20healthy%20lifestyle%20shopping%20online%20happy%20seniors%2C%20warm%20orange%20theme%2C%20e-commerce%20banner%2C%20flat%20illustration%20style&image_size=landscape_16_9' },
  { text: '智能穿戴 守护健康', color: 'linear-gradient(135deg, #4A90D9, #6BA5E3)', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20watch%20fitness%20band%20elderly%20health%20monitoring%20wearable%20device%2C%20blue%20technology%20theme%2C%20e-commerce%20banner%2C%20flat%20illustration%20style&image_size=landscape_16_9' },
  { text: '适老好物 精选推荐', color: 'linear-gradient(135deg, #52C41A, #73D13D)', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=elderly%20friendly%20products%20daily%20care%20items%20home%20safety%20aids%2C%20green%20fresh%20theme%2C%20e-commerce%20banner%2C%20flat%20illustration%20style&image_size=landscape_16_9' }
])

const categories = ref([
  { id: 1, name: '健康养生', bgColor: '#E8F5E9', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=health%20herbal%20wellness%20green%20leaves%20icon%2C%20flat%20design%2C%20white%20background&image_size=square_hd' },
  { id: 2, name: '营养保健', bgColor: '#FFF3E0', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=nutrition%20supplement%20pill%20capsule%20icon%2C%20flat%20design%2C%20white%20background&image_size=square_hd' },
  { id: 3, name: '智能穿戴', bgColor: '#E3F2FD', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20watch%20wearable%20device%20icon%2C%20flat%20design%2C%20white%20background&image_size=square_hd' },
  { id: 4, name: '生活照料', bgColor: '#FCE4EC', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=home%20daily%20care%20living%20icon%2C%20flat%20design%2C%20white%20background&image_size=square_hd' },
  { id: 5, name: '康复辅助', bgColor: '#E0F7FA', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=rehabilitation%20medical%20bandage%20healing%20icon%2C%20flat%20design%2C%20white%20background&image_size=square_hd' },
  { id: 6, name: '居家养老', bgColor: '#F3E5F5', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=comfortable%20sofa%20elderly%20home%20living%20room%20icon%2C%20flat%20design%2C%20white%20background&image_size=square_hd' },
  { id: 7, name: '医疗辅助', bgColor: '#FFEBEE', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=medical%20hospital%20cross%20first%20aid%20icon%2C%20flat%20design%2C%20white%20background&image_size=square_hd' },
  { id: 8, name: '出行辅助', bgColor: '#E8EAF6', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=elderly%20walking%20with%20cane%20mobility%20icon%2C%20flat%20design%2C%20white%20background&image_size=square_hd' }
])

const hotProducts = ref([
  {
    id: 1,
    name: '智能健康手环Pro',
    desc: '心率血压血氧三合一监测',
    price: 299,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20health%20fitness%20band%20wristband%2C%20product%20photography%2C%20blue%20gradient%20background&image_size=square_hd'
  },
  {
    id: 2,
    name: '老年人营养奶粉',
    desc: '高钙低糖补充钙质',
    price: 168,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=elderly%20nutrition%20milk%20powder%20can%20packaging%2C%20product%20photography%2C%20warm%20orange%20background&image_size=square_hd'
  },
  {
    id: 3,
    name: '智能跌倒检测器',
    desc: '意外跌倒自动报警',
    price: 399,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20fall%20detector%20safety%20device%2C%20product%20photography%2C%20pink%20gradient%20background&image_size=square_hd'
  },
  {
    id: 4,
    name: '便携式制氧机',
    desc: '居家氧疗专用设备',
    price: 1299,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=portable%20oxygen%20concentrator%20machine%2C%20product%20photography%2C%20cyan%20gradient%20background&image_size=square_hd'
  }
])

const healthProducts = ref([
  { id: 5, name: '氨糖软骨素', price: 228, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=glucosamine%20chondroitin%20supplement%20bottle%2C%20product%20photography%2C%20green%20background&image_size=square_hd' },
  { id: 6, name: '燕窝滋补礼盒', price: 668, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=bird%20nest%20health%20gift%20box%20premium%20packaging%2C%20product%20photography%2C%20golden%20background&image_size=square_hd' },
  { id: 7, name: '西洋参含片', price: 168, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=american%20ginseng%20tablets%20supplement%2C%20product%20photography%2C%20fresh%20green%20background&image_size=square_hd' },
  { id: 8, name: '蜂蜜柚子茶', price: 68, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=honey%20pomelo%20tea%20jar%20glass%20bottle%2C%20product%20photography%2C%20warm%20yellow%20background&image_size=square_hd' }
])

const wearableProducts = ref([
  { id: 9, name: '智能血压计', price: 199, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20blood%20pressure%20monitor%20device%2C%20product%20photography%2C%20blue%20background&image_size=square_hd' },
  { id: 10, name: '智能血糖仪', price: 168, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20blood%20glucose%20meter%20device%2C%20product%20photography%2C%20pink%20background&image_size=square_hd' },
  { id: 11, name: '智能体温计', price: 89, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20digital%20thermometer%20device%2C%20product%20photography%2C%20green%20background&image_size=square_hd' },
  { id: 12, name: '智能心电仪', price: 599, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20ECG%20heart%20monitor%20device%2C%20product%20photography%2C%20red%20background&image_size=square_hd' }
])

const lifeProducts = ref([
  { id: 13, name: '防滑沐浴椅', price: 168, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=anti-slip%20shower%20chair%20bathroom%20safety%20seat%2C%20product%20photography%2C%20cyan%20background&image_size=square_hd' },
  { id: 14, name: '床边扶手架', price: 288, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=bedside%20handrail%20support%20bar%20elderly%2C%20product%20photography%2C%20purple%20background&image_size=square_hd' },
  { id: 15, name: '电动轮椅', price: 2999, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=electric%20wheelchair%20mobility%20scooter%2C%20product%20photography%2C%20blue%20background&image_size=square_hd' },
  { id: 16, name: '助行器', price: 399, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=walker%20walking%20aid%20frame%20elderly%2C%20product%20photography%2C%20green%20background&image_size=square_hd' }
])

const iotDevices = ref([
  { id: 1, name: '智能手环', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20fitness%20band%20bracelet%20icon%2C%20flat%20design%2C%20white%20background&image_size=square_hd', connected: false },
  { id: 2, name: '智能手表', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20watch%20device%20icon%2C%20flat%20design%2C%20white%20background&image_size=square_hd', connected: false },
  { id: 3, name: '血压计', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=blood%20pressure%20monitor%20stethoscope%20icon%2C%20flat%20design%2C%20white%20background&image_size=square_hd', connected: false },
  { id: 4, name: '血糖仪', image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=blood%20glucose%20meter%20test%20kit%20icon%2C%20flat%20design%2C%20white%20background&image_size=square_hd', connected: false }
])

const healthData = ref(null)
const voiceEnabled = ref(true)
const currentBanner = ref(0)
let bannerTimer = null

onMounted(() => {
  loadMockData()
  checkVoiceSetting()
  startBannerAutoPlay()
})

onUnmounted(() => {
  stopBannerAutoPlay()
})

const loadMockData = () => {
  healthData.value = {
    steps: 6850,
    heartRate: '72',
    bloodPressure: '128/85',
    sleepHours: '7.5'
  }
  iotDevices.value[0].connected = true
}

const checkVoiceSetting = () => {
  try {
    voiceEnabled.value = uni.getStorageSync('voiceEnabled') !== false
  } catch (e) {
    console.log('check voice error:', e)
  }
}

const startBannerAutoPlay = () => {
  bannerTimer = setInterval(() => {
    currentBanner.value = (currentBanner.value + 1) % banners.value.length
  }, 4000)
}

const stopBannerAutoPlay = () => {
  if (bannerTimer) {
    clearInterval(bannerTimer)
    bannerTimer = null
  }
}

const goToSearch = () => {
  router.push('/search')
}

const goToCategory = (category) => {
  router.push({
    path: '/category',
    query: { categoryId: category.id, categoryName: category.name }
  })
}

const goToProduct = (product) => {
  uni.showToast({ title: '商品详情开发中', icon: 'none' })
}

const goToProductList = (type) => {
  uni.showToast({ title: '商品列表开发中', icon: 'none' })
}

const goToHealth = () => {
  uni.showToast({ title: '健康数据开发中', icon: 'none' })
}

const addToCart = (product) => {
  store.addToCart(product)
  uni.showToast({
    title: '已加入购物车',
    icon: 'success'
  })
}

const toggleVoice = () => {
  voiceEnabled.value = !voiceEnabled.value
  store.setVoiceEnabled(voiceEnabled.value)
  uni.showToast({
    title: voiceEnabled.value ? '语音播报已开启' : '语音播报已关闭',
    icon: 'none'
  })
}

const connectDevice = (device) => {
  if (device.connected) {
    uni.showToast({ title: '设备已连接', icon: 'success' })
    return
  }

  uni.showModal({
    title: '连接设备',
    content: `是否连接${device.name}？`,
    success: (res) => {
      if (res.confirm) {
        device.connected = true
        uni.showToast({ title: '连接成功', icon: 'success' })
      }
    }
  })
}
</script>

<style lang="scss" scoped>
.home-container {
  min-height: 100vh;
  background: #F8F8F8;
  padding-bottom: 60px;
}

.header {
  display: flex;
  align-items: center;
  padding: 8px 12px;
  background: #FFFFFF;
  position: sticky;
  top: 0;
  z-index: 99;
}

.search-bar {
  flex: 1;
  display: flex;
  align-items: center;
  height: 36px;
  background: #F5F5F5;
  border-radius: 18px;
  padding: 0 12px;
  margin-right: 8px;
}

.search-icon {
  width: 16px;
  height: 16px;
  margin-right: 6px;
}

.search-placeholder {
  font-size: 16px;
  color: #999999;
}

.voice-btn {
  width: 36px;
  height: 36px;
  background: #F5F5F5;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  border: none;
  padding: 0;
  cursor: pointer;
}

.voice-icon-img {
  width: 16px;
  height: 16px;
}

.content {
  padding-bottom: 20px;
}

.banner-section {
  background: #FFFFFF;
  padding: 8px 0;
}

.banner-swiper {
  height: 160px;
  margin: 0 12px;
  border-radius: 8px;
  overflow: hidden;
  position: relative;
}

.banner-slide {
  width: 100%;
  height: 100%;
  position: relative;
  overflow: hidden;
}

.banner-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.banner-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0.7;
}

.banner-text {
  font-size: 24px;
  font-weight: bold;
  color: #FFFFFF;
}

.banner-dots {
  position: absolute;
  bottom: 8px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  gap: 6px;
}

.dot {
  width: 8px;
  height: 8px;
  border-radius: 4px;
  background: rgba(255, 255, 255, 0.5);
  transition: all 0.3s;

  &.active {
    background: #FFFFFF;
    width: 16px;
  }
}

.category-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 8px;
  padding: 12px;
  background: #FFFFFF;
}

.category-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.category-icon-wrapper {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 6px;
  overflow: hidden;
}

.category-img {
  width: 32px;
  height: 32px;
  object-fit: contain;
}

.category-name {
  font-size: 14px;
  color: #333333;
}

.health-tips {
  margin: 8px 12px;
  background: linear-gradient(135deg, #E64D00 0%, #FF6B2C 100%);
  border-radius: 8px;
  padding: 12px;
}

.tips-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}

.tips-title {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 18px;
  font-weight: bold;
  color: #FFFFFF;
}

.health-icon-img {
  width: 22px;
  height: 22px;
}

.tips-more {
  font-size: 14px;
  color: rgba(255, 255, 255, 0.8);
}

.tips-content {
  display: flex;
  justify-content: space-between;
}

.tip-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.tip-value {
  font-size: 21px;
  font-weight: bold;
  color: #FFFFFF;
}

.tip-label {
  font-size: 12px;
  color: rgba(255, 255, 255, 0.8);
  margin-top: 2px;
}

.section {
  background: #FFFFFF;
  padding: 12px;
  margin-bottom: 8px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.section-title {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 18px;
  font-weight: bold;
  color: #333333;
}

.section-icon-img {
  width: 22px;
  height: 22px;
}

.section-more {
  font-size: 14px;
  color: #E64D00;
}

.product-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
}

.product-card {
  background: #F8F8F8;
  border-radius: 6px;
  overflow: hidden;
}

.product-image-wrapper {
  width: 100%;
  height: 150px;
  overflow: hidden;
}

.product-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.product-info {
  padding: 8px;
}

.product-name {
  font-size: 16px;
  font-weight: bold;
  color: #333333;
  display: block;
  margin-bottom: 4px;
}

.product-desc {
  font-size: 13px;
  color: #666666;
  display: block;
  margin-bottom: 6px;
}

.product-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.product-price {
  font-size: 18px;
  font-weight: bold;
  color: #E64D00;
}

.add-cart-btn {
  padding: 6px 12px;
  background: #E64D00;
  color: #FFFFFF;
  font-size: 14px;
  border-radius: 12px;
  border: none;
  cursor: pointer;
}

.product-scroll {
  display: flex;
  overflow-x: auto;
  gap: 8px;
  padding-bottom: 4px;

  &::-webkit-scrollbar {
    display: none;
  }
}

.product-scroll-item {
  min-width: 120px;
  flex-shrink: 0;
}

.scroll-product-image {
  width: 120px;
  height: 120px;
  border-radius: 6px;
  overflow: hidden;
}

.scroll-product-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.scroll-product-name {
  font-size: 14px;
  color: #333333;
  display: block;
  margin-top: 6px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.scroll-product-price {
  font-size: 16px;
  font-weight: bold;
  color: #E64D00;
  display: block;
  margin-top: 4px;
}

.iot-section {
  background: #FFFFFF;
  padding: 12px;
  margin-bottom: 8px;
}

.iot-header {
  margin-bottom: 10px;
}

.iot-devices {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 8px;
}

.iot-device {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 12px;
  background: #F8F8F8;
  border-radius: 6px;
  cursor: pointer;
}

.device-img {
  width: 40px;
  height: 40px;
  object-fit: contain;
  margin-bottom: 6px;
}

.device-name {
  font-size: 14px;
  color: #333333;
  margin-bottom: 4px;
}

.device-status {
  font-size: 12px;
  color: #999999;

  &.connected {
    color: #4CD964;
  }
}

.bottom-tip {
  text-align: center;
  padding: 16px;
  color: #999999;
  font-size: 14px;
}
</style>

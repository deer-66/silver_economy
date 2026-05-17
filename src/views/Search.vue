<template>
  <div class="page-container search-container">
    <div class="header">
      <button class="back-btn" @click="goBack">‹ 返回</button>
      <div class="search-input-wrapper">
        <img class="search-icon" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=search magnifying glass icon, flat design, orange color, white background&image_size=square_hd" alt="搜索" />
        <input
          class="search-input"
          type="text"
          v-model="keyword"
          placeholder="搜索商品名称"
          @focus="onInputFocus"
          @input="onInputChange"
        />
        <button
          v-if="keyword"
          class="clear-btn"
          @click="clearKeyword"
        >×</button>
      </div>
      <button class="search-btn" @click="doSearch">搜索</button>
    </div>

    <div class="voice-search-bar" @click="startVoiceSearch">
      <img class="voice-search-icon" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=microphone voice recording icon, flat design, orange color, white background&image_size=square_hd" alt="语音" />
      <span>语音搜索</span>
      <span class="voice-status" v-if="isListening">正在聆听...</span>
    </div>

    <div class="content">
      <div class="hot-searches" v-if="!hasSearched">
        <div class="section-title">
          <img class="section-icon" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=hot trending flame icon, flat design, orange color&image_size=square_hd" alt="热门" />
          热门搜索
        </div>
        <div class="hot-tags">
          <span
            class="hot-tag"
            v-for="item in hotSearches"
            :key="item"
            @click="searchHot(item)"
          >{{ item }}</span>
        </div>
      </div>

      <div class="search-history" v-if="!hasSearched && history.length > 0">
        <div class="section-title">
          <img class="section-icon" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=clock history time icon, flat design, gray color&image_size=square_hd" alt="历史" />
          搜索历史
          <span class="clear-history" @click="clearHistory">清空</span>
        </div>
        <div class="history-tags">
          <span
            class="history-tag"
            v-for="(item, index) in history"
            :key="index"
            @click="searchHistory(item)"
          >
            {{ item }}
            <span class="delete-tag" @click.stop="deleteHistory(index)">×</span>
          </span>
        </div>
      </div>

      <div class="search-results" v-if="hasSearched">
        <div class="results-header" v-if="results.length > 0">
          <span class="results-count">找到 {{ results.length }} 件商品</span>
        </div>
        <div class="empty-results" v-else>
          <img class="empty-icon" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=empty search no results found icon, flat design, gray color&image_size=square_hd" alt="无结果" />
          <span class="empty-text">未找到相关商品</span>
          <span class="empty-tip">换个关键词试试吧</span>
        </div>

        <div class="product-list">
          <div
            class="product-card"
            v-for="product in results"
            :key="product.id"
            @click="goToProduct(product)"
          >
            <div class="product-image-wrapper">
              <img class="product-img" :src="product.image" :alt="product.name" />
            </div>
            <div class="product-info">
              <span class="product-name" v-html="highlightKeyword(product.name)"></span>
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
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useStore } from '../store'

const router = useRouter()
const route = useRoute()
const store = useStore()

const keyword = ref('')
const results = ref([])
const hasSearched = ref(false)
const isListening = ref(false)

const hotSearches = ref([
  '智能手环', '血压计', '营养奶粉', '电动轮椅',
  '防滑沐浴椅', '西洋参', '血糖仪', '助听器'
])

const history = ref([])

const allProducts = ref([
  {
    id: 1,
    name: '智能健康手环Pro',
    desc: '心率血压血氧三合一监测',
    price: 299,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart health fitness band wristband, product photography, blue gradient background&image_size=square_hd'
  },
  {
    id: 2,
    name: '老年人营养奶粉',
    desc: '高钙低糖补充钙质',
    price: 168,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=elderly nutrition milk powder can packaging, product photography, warm orange background&image_size=square_hd'
  },
  {
    id: 3,
    name: '智能跌倒检测器',
    desc: '意外跌倒自动报警',
    price: 399,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart fall detector safety device, product photography, pink gradient background&image_size=square_hd'
  },
  {
    id: 4,
    name: '便携式制氧机',
    desc: '居家氧疗专用设备',
    price: 1299,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=portable oxygen concentrator machine, product photography, cyan gradient background&image_size=square_hd'
  },
  {
    id: 5,
    name: '氨糖软骨素',
    desc: '关节养护增强骨骼',
    price: 228,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=glucosamine chondroitin supplement bottle, product photography, green background&image_size=square_hd'
  },
  {
    id: 6,
    name: '燕窝滋补礼盒',
    desc: '高端滋补品送礼首选',
    price: 668,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=bird nest health gift box premium packaging, product photography, golden background&image_size=square_hd'
  },
  {
    id: 7,
    name: '西洋参含片',
    desc: '补气养阴清热生津',
    price: 168,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=american ginseng tablets supplement, product photography, fresh green background&image_size=square_hd'
  },
  {
    id: 8,
    name: '蜂蜜柚子茶',
    desc: '润喉止咳天然蜂蜜',
    price: 68,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=honey pomelo tea jar glass bottle, product photography, warm yellow background&image_size=square_hd'
  },
  {
    id: 9,
    name: '智能血压计',
    desc: '精准测量语音播报',
    price: 199,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart blood pressure monitor device, product photography, blue background&image_size=square_hd'
  },
  {
    id: 10,
    name: '智能血糖仪',
    desc: '免调纸精准测量',
    price: 168,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart blood glucose meter device, product photography, pink background&image_size=square_hd'
  },
  {
    id: 11,
    name: '智能体温计',
    desc: '红外测温快速精准',
    price: 89,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart digital thermometer device, product photography, green background&image_size=square_hd'
  },
  {
    id: 12,
    name: '智能心电仪',
    desc: '实时监测心脏健康',
    price: 599,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart ECG heart monitor device, product photography, red background&image_size=square_hd'
  },
  {
    id: 13,
    name: '防滑沐浴椅',
    desc: '浴室安全折叠座椅',
    price: 168,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=anti-slip shower chair bathroom safety seat, product photography, cyan background&image_size=square_hd'
  },
  {
    id: 14,
    name: '床边扶手架',
    desc: '起身助力安全护栏',
    price: 288,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=bedside handrail support bar elderly, product photography, purple background&image_size=square_hd'
  },
  {
    id: 15,
    name: '电动轮椅',
    desc: '轻便折叠智能遥控',
    price: 2999,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=electric wheelchair mobility scooter, product photography, blue background&image_size=square_hd'
  },
  {
    id: 16,
    name: '助行器',
    desc: '四脚稳固折叠便携',
    price: 399,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=walker walking aid frame elderly, product photography, green background&image_size=square_hd'
  },
  {
    id: 17,
    name: '智能助听器',
    desc: '隐形充电降噪清晰',
    price: 899,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart hearing aid device ear, product photography, silver background&image_size=square_hd'
  },
  {
    id: 18,
    name: '老人手机大字版',
    desc: '大字体大声音长待机',
    price: 299,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=elderly mobile phone large button, product photography, black background&image_size=square_hd'
  }
])

onMounted(() => {
  loadHistory()
  if (route.query.keyword) {
    keyword.value = route.query.keyword
    doSearch()
  }
})

const loadHistory = () => {
  try {
    const saved = uni.getStorageSync('searchHistory')
    if (saved) {
      history.value = saved
    }
  } catch (e) {
    console.log('load history error:', e)
  }
}

const saveHistory = (word) => {
  if (!word) return
  const newHistory = [word, ...history.value.filter(h => h !== word)].slice(0, 10)
  history.value = newHistory
  try {
    uni.setStorageSync('searchHistory', newHistory)
  } catch (e) {
    console.log('save history error:', e)
  }
}

const clearHistory = () => {
  uni.showModal({
    title: '确认清空',
    content: '确定要清空搜索历史吗？',
    success: (res) => {
      if (res.confirm) {
        history.value = []
        uni.removeStorageSync('searchHistory')
        uni.showToast({ title: '已清空', icon: 'success' })
      }
    }
  })
}

const deleteHistory = (index) => {
  history.value.splice(index, 1)
  uni.setStorageSync('searchHistory', history.value)
}

const doSearch = () => {
  const kw = keyword.value.trim()
  if (!kw) {
    uni.showToast({ title: '请输入搜索关键词', icon: 'none' })
    return
  }

  hasSearched.value = true
  saveHistory(kw)

  results.value = allProducts.value.filter(p =>
    p.name.toLowerCase().includes(kw.toLowerCase()) ||
    p.desc.toLowerCase().includes(kw.toLowerCase())
  )

  speakText(`搜索${kw}，找到${results.value.length}件商品`)
}

const searchHot = (item) => {
  keyword.value = item
  doSearch()
}

const searchHistory = (item) => {
  keyword.value = item
  doSearch()
}

const clearKeyword = () => {
  keyword.value = ''
}

const onInputFocus = () => {
}

const onInputChange = () => {
}

const highlightKeyword = (text) => {
  if (!keyword.value) return text
  const reg = new RegExp(`(${keyword.value})`, 'gi')
  return text.replace(reg, '<span class="highlight">$1</span>')
}

const goBack = () => {
  router.back()
}

const goToProduct = (product) => {
  uni.showToast({ title: '商品详情开发中', icon: 'none' })
}

const addToCart = (product) => {
  store.addToCart(product)
  uni.showToast({
    title: '已加入购物车',
    icon: 'success'
  })
  speakText(`${product.name}已加入购物车`)
}

const startVoiceSearch = () => {
  if (isListening.value) {
    stopVoiceSearch()
    return
  }

  if (!('webkitSpeechRecognition' in window) && !('SpeechRecognition' in window)) {
    uni.showToast({ title: '您的浏览器不支持语音识别', icon: 'none' })
    return
  }

  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition
  const recognition = new SpeechRecognition()

  recognition.lang = 'zh-CN'
  recognition.continuous = false
  recognition.interimResults = true

  recognition.onstart = () => {
    isListening.value = true
    speakText('请说出您要搜索的商品名称')
  }

  recognition.onresult = (event) => {
    let transcript = ''
    for (let i = event.resultIndex; i < event.results.length; i++) {
      transcript += event.results[i][0].transcript
    }
    keyword.value = transcript

    if (event.results[event.results.length - 1].isFinal) {
      isListening.value = false
      setTimeout(() => {
        doSearch()
      }, 500)
    }
  }

  recognition.onerror = (event) => {
    isListening.value = false
    let errorMsg = '语音识别失败'
    switch (event.error) {
      case 'not-allowed':
        errorMsg = '请允许麦克风权限'
        break
      case 'no-speech':
        errorMsg = '未检测到语音'
        break
      case 'network':
        errorMsg = '网络错误'
        break
    }
    uni.showToast({ title: errorMsg, icon: 'none' })
  }

  recognition.onend = () => {
    isListening.value = false
  }

  recognition.start()
}

const stopVoiceSearch = () => {
  isListening.value = false
}

const speakText = (text) => {
  if ('speechSynthesis' in window) {
    window.speechSynthesis.cancel()
    const utterance = new SpeechSynthesisUtterance(text)
    utterance.lang = 'zh-CN'
    utterance.rate = 0.85
    utterance.pitch = 1
    utterance.volume = 1
    window.speechSynthesis.speak(utterance)
  }
}
</script>

<style lang="scss" scoped>
.search-container {
  min-height: 100vh;
  background: #F8F8F8;
}

.header {
  display: flex;
  align-items: center;
  padding: 8px 12px;
  background: #FFFFFF;
  position: sticky;
  top: 0;
  z-index: 99;
  gap: 8px;
}

.back-btn {
  font-size: 20px;
  color: #E64D00;
  background: none;
  padding: 8px;
  cursor: pointer;
}

.search-input-wrapper {
  flex: 1;
  display: flex;
  align-items: center;
  height: 40px;
  background: #F5F5F5;
  border-radius: 20px;
  padding: 0 12px;
}

.search-icon {
  width: 18px;
  height: 18px;
  margin-right: 8px;
}

.search-input {
  flex: 1;
  height: 100%;
  background: none;
  border: none;
  font-size: 16px;
  color: #333333;
}

.search-input::placeholder {
  color: #999999;
}

.clear-btn {
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: #CCCCCC;
  color: #FFFFFF;
  font-size: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0;
  cursor: pointer;
}

.search-btn {
  padding: 8px 16px;
  background: #E64D00;
  color: #FFFFFF;
  font-size: 16px;
  border-radius: 20px;
  cursor: pointer;
}

.voice-search-bar {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 16px;
  margin: 12px;
  background: linear-gradient(135deg, #E64D00 0%, #FF6B2C 100%);
  border-radius: 12px;
  color: #FFFFFF;
  font-size: 18px;
  font-weight: bold;
  cursor: pointer;
}

.voice-search-icon {
  width: 28px;
  height: 28px;
}

.voice-status {
  font-size: 14px;
  opacity: 0.9;
  animation: pulse 1.5s infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 0.9; }
  50% { opacity: 0.5; }
}

.content {
  padding: 0 12px 20px;
}

.section-title {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 18px;
  font-weight: bold;
  color: #333333;
  margin-bottom: 12px;
}

.section-icon {
  width: 22px;
  height: 22px;
}

.hot-searches, .search-history {
  margin-top: 16px;
  padding: 16px;
  background: #FFFFFF;
  border-radius: 12px;
}

.hot-tags, .history-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.hot-tag, .history-tag {
  padding: 8px 16px;
  background: #FFF3E0;
  color: #E64D00;
  font-size: 16px;
  border-radius: 20px;
  cursor: pointer;
}

.history-tag {
  background: #F5F5F5;
  color: #666666;
  display: flex;
  align-items: center;
  gap: 4px;
}

.delete-tag {
  font-size: 14px;
  color: #999999;
  margin-left: 4px;
}

.clear-history {
  margin-left: auto;
  font-size: 14px;
  color: #999999;
  cursor: pointer;
}

.empty-results {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 48px 0;
}

.empty-icon {
  width: 120px;
  height: 120px;
  margin-bottom: 16px;
}

.empty-text {
  font-size: 18px;
  color: #666666;
  margin-bottom: 8px;
}

.empty-tip {
  font-size: 14px;
  color: #999999;
}

.results-header {
  padding: 12px 0;
}

.results-count {
  font-size: 16px;
  color: #666666;
}

.product-list {
  margin-top: 12px;
}

.product-card {
  display: flex;
  background: #FFFFFF;
  border-radius: 12px;
  padding: 12px;
  margin-bottom: 12px;
}

.product-image-wrapper {
  width: 120px;
  height: 120px;
  border-radius: 8px;
  overflow: hidden;
  flex-shrink: 0;
}

.product-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.product-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  margin-left: 12px;
}

.product-name {
  font-size: 18px;
  font-weight: bold;
  color: #333333;
  line-height: 1.4;
  margin-bottom: 4px;
}

.product-desc {
  font-size: 14px;
  color: #666666;
  margin-bottom: 8px;
}

.product-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.product-price {
  font-size: 22px;
  font-weight: bold;
  color: #E64D00;
}

.add-cart-btn {
  padding: 8px 16px;
  background: #E64D00;
  color: #FFFFFF;
  font-size: 16px;
  border-radius: 20px;
  cursor: pointer;
}

.highlight {
  color: #E64D00;
  font-weight: bold;
}
</style>

<template>
  <div class="page-container settings-container">
    <div class="header">
      <span class="back-btn" @click="goBack">‹</span>
      <span class="title">系统设置</span>
      <span class="placeholder"></span>
    </div>

    <div class="content">
      <div class="setting-group">
        <span class="group-title">显示设置</span>
        <div class="setting-item" @click="toggleElderlyMode">
          <span class="item-label">长辈模式</span>
          <span class="toggle-switch" :class="{ active: elderlyMode }">
            <span class="toggle-knob"></span>
          </span>
        </div>
        <div class="setting-item" @click="toggleVoice">
          <span class="item-label">语音播报</span>
          <span class="toggle-switch" :class="{ active: voiceEnabled }">
            <span class="toggle-knob"></span>
          </span>
        </div>
        <div class="setting-item" @click="adjustFontSize">
          <span class="item-label">字体大小</span>
          <span class="item-value">{{ fontSizeLabel }}</span>
          <span class="item-arrow">›</span>
        </div>
      </div>

      <div class="setting-group">
        <span class="group-title">通知设置</span>
        <div class="setting-item" @click="toggleOrderNotify">
          <span class="item-label">订单通知</span>
          <span class="toggle-switch" :class="{ active: orderNotify }">
            <span class="toggle-knob"></span>
          </span>
        </div>
        <div class="setting-item" @click="togglePromoNotify">
          <span class="item-label">促销通知</span>
          <span class="toggle-switch" :class="{ active: promoNotify }">
            <span class="toggle-knob"></span>
          </span>
        </div>
      </div>

      <div class="setting-group">
        <span class="group-title">隐私设置</span>
        <div class="setting-item" @click="showPrivacy">
          <span class="item-label">隐私政策</span>
          <span class="item-arrow">›</span>
        </div>
        <div class="setting-item" @click="showTerms">
          <span class="item-label">用户协议</span>
          <span class="item-arrow">›</span>
        </div>
      </div>

      <div class="setting-group">
        <span class="group-title">其他</span>
        <div class="setting-item" @click="clearCache">
          <span class="item-label">清除缓存</span>
          <span class="item-value">{{ cacheSize }}</span>
          <span class="item-arrow">›</span>
        </div>
        <div class="setting-item" @click="showAbout">
          <span class="item-label">关于我们</span>
          <span class="item-arrow">›</span>
        </div>
        <div class="setting-item" @click="showVersion">
          <span class="item-label">当前版本</span>
          <span class="item-value">{{ appVersion }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const elderlyMode = ref(true)
const voiceEnabled = ref(true)
const orderNotify = ref(true)
const promoNotify = ref(false)
const cacheSize = ref('12.5MB')
const appVersion = ref('1.0.0')
const fontSizeLevel = ref(2)

const fontSizeLabels = ['小', '标准', '大', '超大']
const fontSizeLabel = fontSizeLabels[fontSizeLevel.value - 1]

const goBack = () => {
  router.back()
}

const toggleElderlyMode = () => {
  elderlyMode.value = !elderlyMode.value
  uni.showToast({ title: elderlyMode.value ? '长辈模式已开启' : '长辈模式已关闭', icon: 'none' })
}

const toggleVoice = () => {
  voiceEnabled.value = !voiceEnabled.value
  uni.showToast({ title: voiceEnabled.value ? '语音播报已开启' : '语音播报已关闭', icon: 'none' })
}

const adjustFontSize = () => {
  fontSizeLevel.value = fontSizeLevel.value >= 4 ? 1 : fontSizeLevel.value + 1
  uni.showToast({ title: `字体大小：${fontSizeLabels[fontSizeLevel.value - 1]}`, icon: 'none' })
}

const toggleOrderNotify = () => {
  orderNotify.value = !orderNotify.value
  uni.showToast({ title: orderNotify.value ? '订单通知已开启' : '订单通知已关闭', icon: 'none' })
}

const togglePromoNotify = () => {
  promoNotify.value = !promoNotify.value
  uni.showToast({ title: promoNotify.value ? '促销通知已开启' : '促销通知已关闭', icon: 'none' })
}

const showPrivacy = () => {
  uni.showToast({ title: '隐私政策页面开发中', icon: 'none' })
}

const showTerms = () => {
  uni.showToast({ title: '用户协议页面开发中', icon: 'none' })
}

const clearCache = () => {
  uni.showModal({
    title: '清除缓存',
    content: '确定要清除缓存吗？',
    success: (res) => {
      if (res.confirm) {
        cacheSize.value = '0MB'
        uni.showToast({ title: '缓存已清除', icon: 'success' })
      }
    }
  })
}

const showAbout = () => {
  uni.showModal({
    title: '关于银发商城',
    content: '银发商城 v1.0.0\n\n专为老年人打造的适老化电商平台\n让购物更简单，生活更美好',
    showCancel: false
  })
}

const showVersion = () => {
  uni.showToast({ title: `当前版本：${appVersion.value}`, icon: 'none' })
}
</script>

<style lang="scss" scoped>
.settings-container {
  min-height: 100vh;
  background: #F8F8F8;
}

.header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 16px;
  background: #FFFFFF;
}

.back-btn {
  width: 32px;
  height: 32px;
  line-height: 32px;
  font-size: 24px;
  color: #333333;
  text-align: center;
}

.title {
  font-size: 18px;
  font-weight: bold;
  color: #333333;
}

.placeholder {
  width: 32px;
}

.content {
  padding: 12px 16px;
}

.setting-group {
  background: #FFFFFF;
  border-radius: 8px;
  padding: 12px 16px;
  margin-bottom: 12px;
}

.group-title {
  font-size: 13px;
  color: #999999;
  margin-bottom: 8px;
  display: block;
}

.setting-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 0;
  border-bottom: 1px solid #F5F5F5;

  &:last-child {
    border-bottom: none;
  }
}

.item-label {
  font-size: 16px;
  color: #333333;
}

.item-value {
  font-size: 14px;
  color: #999999;
  margin-right: 8px;
}

.item-arrow {
  font-size: 18px;
  color: #CCCCCC;
}

.toggle-switch {
  width: 44px;
  height: 24px;
  background: #CCCCCC;
  border-radius: 12px;
  position: relative;
  transition: background 0.3s;

  &.active {
    background: #E64D00;
  }
}

.toggle-knob {
  width: 20px;
  height: 20px;
  background: #FFFFFF;
  border-radius: 50%;
  position: absolute;
  top: 2px;
  left: 2px;
  transition: left 0.3s;
}

.toggle-switch.active .toggle-knob {
  left: 22px;
}
</style>

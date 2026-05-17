<template>
  <div class="page-container profile-container">
    <div class="profile-header">
      <div class="avatar">
        <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
          <circle cx="12" cy="8" r="4" fill="#E64D00"/>
          <path d="M4 20c0-4.418 3.582-8 8-8s8 3.582 8 8" stroke="#E64D00" stroke-width="2" stroke-linecap="round"/>
        </svg>
      </div>
      <div class="info-text">
        <span class="nickname">{{ userInfo.nickname || '银发用户' }}</span>
        <span class="phone">{{ userInfo.phone || '未登录' }}</span>
      </div>
    </div>

    <div class="order-grid">
      <div class="order-item" @click="goToOrder('pending-pay')">
        <div class="order-badge-wrapper">
          <span class="order-count" v-if="orderCounts.pendingPay > 0">{{ orderCounts.pendingPay }}</span>
        </div>
        <span class="order-name">待付款</span>
      </div>
      <div class="order-item" @click="goToOrder('pending-ship')">
        <div class="order-badge-wrapper">
          <span class="order-count" v-if="orderCounts.pendingShip > 0">{{ orderCounts.pendingShip }}</span>
        </div>
        <span class="order-name">待发货</span>
      </div>
      <div class="order-item" @click="goToOrder('pending-receive')">
        <div class="order-badge-wrapper">
          <span class="order-count" v-if="orderCounts.pendingReceive > 0">{{ orderCounts.pendingReceive }}</span>
        </div>
        <span class="order-name">待收货</span>
      </div>
      <div class="order-item" @click="goToOrder('completed')">
        <span class="order-name">已完成</span>
      </div>
      <div class="order-item" @click="goToOrder('refund')">
        <span class="order-name">退款</span>
      </div>
    </div>

    <div class="health-card" @click="goToHealth">
      <div class="health-header">
        <span class="health-title">健康数据</span>
        <span class="health-more">查看更多 &gt;</span>
      </div>
      <div class="health-grid">
        <div class="health-item">
          <span class="health-value">{{ mockHealth.steps }}</span>
          <span class="health-label">今日步数</span>
        </div>
        <div class="health-item">
          <span class="health-value">{{ mockHealth.heartRate }}</span>
          <span class="health-label">心率(次/分)</span>
        </div>
        <div class="health-item">
          <span class="health-value">{{ mockHealth.bloodPressure }}</span>
          <span class="health-label">血压(mmHg)</span>
        </div>
        <div class="health-item">
          <span class="health-value">{{ mockHealth.sleepHours }}</span>
          <span class="health-label">睡眠(小时)</span>
        </div>
      </div>
    </div>

    <div class="tools-section">
      <span class="section-title">常用工具</span>
      <div class="tools-grid">
        <div class="tool-item" @click="goToAddress">
          <svg class="tool-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5a2.5 2.5 0 1 1 0-5 2.5 2.5 0 0 1 0 5z" fill="#E64D00"/>
          </svg>
          <span class="tool-name">收货地址</span>
        </div>
        <div class="tool-item" @click="goToChildBind">
          <svg class="tool-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <circle cx="9" cy="7" r="3" fill="#E64D00"/>
            <circle cx="17" cy="9" r="2.5" fill="#E64D00"/>
            <path d="M3 21v-2a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v2" stroke="#E64D00" stroke-width="2"/>
            <path d="M15 17h2a3 3 0 0 1 3 3v1" stroke="#E64D00" stroke-width="2"/>
          </svg>
          <span class="tool-name">子女绑定</span>
        </div>
        <div class="tool-item" @click="goToHealth">
          <svg class="tool-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z" fill="#E64D00"/>
          </svg>
          <span class="tool-name">健康数据</span>
        </div>
        <div class="tool-item" @click="goToAftermarket">
          <svg class="tool-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M22.7 19l-9.1-9.1c.9-2.3.4-5-1.5-6.9-2-2-5-2.4-7.4-1.3L9 6 6 9 1.6 4.7C.4 7.1.9 10.1 2.9 12.1c1.9 1.9 4.6 2.4 6.9 1.5l9.1 9.1c.4.4 1 .4 1.4 0l2.3-2.3c.5-.4.5-1.1.1-1.4z" fill="#E64D00"/>
          </svg>
          <span class="tool-name">售后申请</span>
        </div>
        <div class="tool-item" @click="contactService">
          <svg class="tool-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M20 15.5c-1.25 0-2.45-.2-3.57-.57-.35-.11-.74-.03-1.02.24l-2.2 2.2c-2.83-1.44-5.15-3.75-6.59-6.59l2.2-2.21c.28-.26.36-.65.25-1C8.7 6.45 8.5 5.25 8.5 4c0-.55-.45-1-1-1H4c-.55 0-1 .45-1 1 0 9.39 7.61 17 17 17 .55 0 1-.45 1-1v-3.5c0-.55-.45-1-1-1z" fill="#E64D00"/>
          </svg>
          <span class="tool-name">联系客服</span>
        </div>
        <div class="tool-item" @click="goToSettings">
          <svg class="tool-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M19.14 12.94c.04-.3.06-.61.06-.94 0-.32-.02-.64-.07-.94l2.03-1.58a.49.49 0 0 0 .12-.61l-1.92-3.32a.49.49 0 0 0-.59-.22l-2.39.96c-.5-.38-1.03-.7-1.62-.94l-.36-2.54a.484.484 0 0 0-.48-.41h-3.84c-.24 0-.43.17-.47.41l-.36 2.54c-.59.24-1.13.57-1.62.94l-2.39-.96a.49.49 0 0 0-.59.22L2.74 8.87c-.12.21-.08.47.12.61l2.03 1.58c-.05.3-.07.62-.07.94s.02.64.07.94l-2.03 1.58a.49.49 0 0 0-.12.61l1.92 3.32c.12.22.37.29.59.22l2.39-.96c.5.38 1.03.7 1.62.94l.36 2.54c.05.24.24.41.48.41h3.84c.24 0 .44-.17.47-.41l.36-2.54c.59-.24 1.13-.56 1.62-.94l2.39.96c.22.08.47 0 .59-.22l1.92-3.32c.12-.22.07-.47-.12-.61l-2.01-1.58zM12 15.6A3.6 3.6 0 1 1 12 8.4a3.6 3.6 0 0 1 0 7.2z" fill="#E64D00"/>
          </svg>
          <span class="tool-name">系统设置</span>
        </div>
      </div>
    </div>

    <div class="setting-row" @click="toggleVoice">
      <span class="row-text">语音播报</span>
      <span class="toggle-switch" :class="{ active: voiceEnabled }">
        <span class="toggle-knob"></span>
      </span>
    </div>

    <div class="setting-row" @click="toggleElderlyMode">
      <span class="row-text">长辈模式</span>
      <span class="toggle-switch" :class="{ active: isElderlyMode }">
        <span class="toggle-knob"></span>
      </span>
    </div>

    <button class="logout-btn" @click="handleLogout" v-if="isLoggedIn">退出登录</button>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useStore } from '../store'

const router = useRouter()
const store = useStore()

const userInfo = ref({
  id: 'user_001',
  nickname: '银发用户',
  phone: '138****8888',
  avatar: ''
})

const isLoggedIn = ref(true)
const isElderlyMode = ref(true)
const voiceEnabled = ref(true)

const orderCounts = ref({
  pendingPay: 2,
  pendingShip: 1,
  pendingReceive: 3
})

const mockHealth = ref({
  steps: 6850,
  heartRate: 72,
  bloodPressure: '128/85',
  sleepHours: 7.5
})

const toggleVoice = () => {
  voiceEnabled.value = !voiceEnabled.value
  store.setVoiceEnabled(voiceEnabled.value)
  uni.showToast({ title: voiceEnabled.value ? '语音播报已开启' : '语音播报已关闭', icon: 'none' })
}

const toggleElderlyMode = () => {
  isElderlyMode.value = !isElderlyMode.value
  store.setElderlyMode(isElderlyMode.value)
  uni.showToast({ title: isElderlyMode.value ? '长辈模式已开启' : '长辈模式已关闭', icon: 'none' })
}

const goToOrder = (status) => {
  router.push({ path: '/orders', query: { status } })
}

const goToHealth = () => {
  router.push('/health')
}

const goToAddress = () => {
  router.push('/address')
}

const goToChildBind = () => {
  router.push('/childbind')
}

const goToAftermarket = () => {
  router.push('/aftersales')
}

const goToSettings = () => {
  router.push('/settings')
}

const contactService = () => {
  router.push('/service')
}

const handleLogout = () => {
  uni.showModal({
    title: '提示',
    content: '确定退出登录吗？',
    success: (res) => {
      if (res.confirm) {
        store.logout()
        isLoggedIn.value = false
        router.push('/login')
      }
    }
  })
}
</script>

<style lang="scss" scoped>
.profile-container {
  min-height: 100vh;
  background: #F8F8F8;
  padding-bottom: 48px;
}

.profile-header {
  background: linear-gradient(135deg, #E64D00 0%, #FF6B2C 100%);
  padding: 30px 16px;
  display: flex;
  align-items: center;
}

.avatar {
  width: 70px;
  height: 70px;
  border-radius: 35px;
  background: #FFFFFF;
  margin-right: 14px;
  display: flex;
  align-items: center;
  justify-content: center;

  svg {
    width: 48px;
    height: 48px;
  }
}

.info-text {
  display: flex;
  flex-direction: column;
}

.nickname {
  font-size: 22px;
  font-weight: bold;
  color: #FFFFFF;
  margin-bottom: 5px;
}

.phone {
  font-size: 15px;
  color: rgba(255, 255, 255, 0.85);
}

.order-grid {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 8px;
  padding: 18px 16px;
  background: #FFFFFF;
  margin-bottom: 10px;
}

.order-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  position: relative;
}

.order-badge-wrapper {
  position: relative;
  margin-bottom: 5px;
}

.order-count {
  position: absolute;
  top: -4px;
  right: -4px;
  background: #FF3B30;
  color: #FFFFFF;
  font-size: 10px;
  min-width: 16px;
  height: 16px;
  line-height: 16px;
  text-align: center;
  border-radius: 8px;
  padding: 0 3px;
}

.order-name {
  font-size: 14px;
  color: #333333;
}

.health-card {
  background: #FFFFFF;
  margin: 0 12px 10px;
  border-radius: 8px;
  padding: 16px;
}

.health-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.health-title {
  font-size: 18px;
  font-weight: bold;
  color: #333333;
}

.health-more {
  font-size: 14px;
  color: #E64D00;
}

.health-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
}

.health-item {
  background: #FFF7F0;
  border-radius: 6px;
  padding: 12px;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.health-value {
  font-size: 24px;
  font-weight: bold;
  color: #E64D00;
  margin-bottom: 4px;
}

.health-label {
  font-size: 13px;
  color: #666666;
}

.tools-section {
  background: #FFFFFF;
  margin: 0 12px 10px;
  border-radius: 8px;
  padding: 16px;
}

.section-title {
  font-size: 18px;
  font-weight: bold;
  color: #333333;
  margin-bottom: 12px;
  display: block;
}

.tools-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
}

.tool-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.tool-icon {
  width: 36px;
  height: 36px;
  margin-bottom: 6px;
}

.tool-name {
  font-size: 14px;
  color: #333333;
}

.setting-row {
  background: #FFFFFF;
  padding: 16px;
  margin: 0 12px 10px;
  border-radius: 8px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.row-text {
  font-size: 17px;
  color: #333333;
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

.logout-btn {
  margin: 30px 16px;
  height: 48px;
  background: #FFFFFF;
  color: #FF3B30;
  font-size: 18px;
  border-radius: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  width: calc(100% - 32px);
}
</style>

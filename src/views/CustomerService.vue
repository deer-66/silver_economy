<template>
  <div class="page-container service-container">
    <div class="header">
      <span class="back-btn" @click="goBack">‹</span>
      <span class="title">联系客服</span>
      <span class="placeholder"></span>
    </div>

    <div class="content">
      <div class="service-card">
        <div class="service-icon">
          <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M20 15.5c-1.25 0-2.45-.2-3.57-.57-.35-.11-.74-.03-1.02.24l-2.2 2.2c-2.83-1.44-5.15-3.75-6.59-6.59l2.2-2.21c.28-.26.36-.65.25-1C8.7 6.45 8.5 5.25 8.5 4c0-.55-.45-1-1-1H4c-.55 0-1 .45-1 1 0 9.39 7.61 17 17 17 .55 0 1-.45 1-1v-3.5c0-.55-.45-1-1-1z" fill="#E64D00"/>
          </svg>
        </div>
        <span class="service-name">客服热线</span>
        <span class="service-value">400-888-8888</span>
        <span class="service-time">服务时间：8:00-22:00</span>
        <button class="call-btn" @click="makeCall">拨打电话</button>
      </div>

      <div class="service-card online">
        <div class="service-icon">
          <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zm0 14H5.17L4 17.17V4h16v12z" fill="#4A90D9"/>
            <path d="M7 9h2v2H7zm4 0h2v2h-2zm4 0h2v2h-2z" fill="#4A90D9"/>
          </svg>
        </div>
        <span class="service-name">在线客服</span>
        <span class="service-value">智能客服小银</span>
        <span class="service-time">7×24小时在线</span>
        <button class="chat-btn" @click="openChat">在线咨询</button>
      </div>

      <div class="faq-section">
        <div class="faq-title">常见问题</div>
        <div class="faq-list">
          <div class="faq-item" v-for="faq in faqs" :key="faq.id" @click="showFaqDetail(faq)">
            <span class="faq-text">{{ faq.question }}</span>
            <span class="faq-arrow">›</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const faqs = ref([
  { id: 1, question: '如何修改收货地址？' },
  { id: 2, question: '如何申请退货退款？' },
  { id: 3, question: '子女代付怎么操作？' },
  { id: 4, question: '智能设备如何绑定？' },
  { id: 5, question: '忘记密码怎么办？' }
])

const goBack = () => {
  router.back()
}

const makeCall = () => {
  uni.showModal({
    title: '客服热线',
    content: '客服热线：400-888-8888\n服务时间：8:00-22:00',
    confirmText: '拨打',
    cancelText: '取消',
    success: (res) => {
      if (res.confirm) {
        uni.showToast({ title: '正在拨打...', icon: 'none' })
      }
    }
  })
}

const openChat = () => {
  uni.showToast({ title: '在线客服功能开发中', icon: 'none' })
}

const showFaqDetail = (faq) => {
  uni.showModal({
    title: '常见问题',
    content: faq.question,
    showCancel: false,
    confirmText: '知道了'
  })
}
</script>

<style lang="scss" scoped>
.service-container {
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
  padding: 16px;
}

.service-card {
  background: #FFFFFF;
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 16px;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;

  &.online {
    .service-icon {
      background: #E3F2FD;
    }
  }
}

.service-icon {
  width: 56px;
  height: 56px;
  background: #FFF7F0;
  border-radius: 28px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 12px;

  svg {
    width: 28px;
    height: 28px;
  }
}

.service-name {
  font-size: 18px;
  font-weight: bold;
  color: #333333;
  margin-bottom: 4px;
}

.service-value {
  font-size: 22px;
  font-weight: bold;
  color: #E64D00;
  margin-bottom: 4px;
}

.service-time {
  font-size: 13px;
  color: #999999;
  margin-bottom: 16px;
}

.call-btn,
.chat-btn {
  width: 200px;
  height: 44px;
  border-radius: 22px;
  font-size: 16px;
  font-weight: bold;
}

.call-btn {
  background: #E64D00;
  color: #FFFFFF;
}

.chat-btn {
  background: #4A90D9;
  color: #FFFFFF;
}

.faq-section {
  background: #FFFFFF;
  border-radius: 12px;
  padding: 16px;
}

.faq-title {
  font-size: 17px;
  font-weight: bold;
  color: #333333;
  margin-bottom: 12px;
}

.faq-list {
  display: flex;
  flex-direction: column;
}

.faq-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 0;
  border-bottom: 1px solid #F5F5F5;

  &:last-child {
    border-bottom: none;
  }
}

.faq-text {
  font-size: 15px;
  color: #333333;
}

.faq-arrow {
  font-size: 18px;
  color: #CCCCCC;
}
</style>

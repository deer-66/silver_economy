<template>
  <div class="page-container login-container">
    <div class="login-header">
      <div class="logo">
        <img src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=shopping%20cart%20e-commerce%20logo%2C%20flat%20design%2C%20orange%20color%2C%20modern%20clean%20style%2C%20elderly%20friendly&image_size=square_hd" alt="银发商城" />
      </div>
      <span class="title">银发商城</span>
      <span class="subtitle">专为老年人打造的购物平台</span>
    </div>

    <div class="login-form">
      <div class="form-item">
        <span class="label">手机号码</span>
        <div class="input-wrapper">
          <input
            class="input"
            type="tel"
            v-model="phone"
            placeholder="请输入手机号码"
            maxlength="11"
            @input="onPhoneInput"
          />
          <button
            v-if="!isCodeSent"
            class="send-btn"
            @click="sendCode"
            :disabled="!isPhoneValid"
          >
            发送验证码
          </button>
          <span v-else class="countdown">{{ countdown }}秒</span>
        </div>
      </div>

      <div class="form-item" v-if="isCodeSent">
        <span class="label">验证码</span>
        <input
          class="input"
          type="tel"
          v-model="code"
          placeholder="请输入验证码"
          maxlength="6"
        />
      </div>

      <button class="login-btn" @click="handleLogin" :disabled="!canLogin">
        登录 / 注册
      </button>

      <div class="divider">
        <div class="line"></div>
        <span class="divider-text">其他登录方式</span>
        <div class="line"></div>
      </div>

      <div class="quick-actions">
        <button class="action-btn" @click="handleChildRegister">
          <img class="action-icon" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=family%20parent%20child%20icon%2C%20flat%20design%2C%20orange%20color%2C%20simple%20clean%20style&image_size=square_hd" alt="子女代注册" />
          <span>子女代注册</span>
        </button>
      </div>
    </div>

    <div class="voice-tip" v-if="voiceEnabled" @click="toggleVoice">
      <img class="voice-icon-img" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=microphone%20voice%20recording%20icon%2C%20flat%20design%2C%20orange%20color%2C%20white%20background&image_size=square_hd" alt="语音播报" />
      <span>语音播报已开启</span>
    </div>

    <div class="agreement">
      <label class="agreement-item">
        <span class="checkbox" :class="{ checked: agreed }" @click="agreed = !agreed"></span>
        <span class="agreement-text">
          我已阅读并同意<span class="link" @click.stop="showAgreement('user')">《用户协议》</span>
          和<span class="link" @click.stop="showAgreement('privacy')">《隐私政策》</span>
        </span>
      </label>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { useStore } from '../store'

const router = useRouter()
const store = useStore()

const phone = ref('')
const code = ref('')
const isCodeSent = ref(false)
const countdown = ref(60)
const agreed = ref(false)
const voiceEnabled = ref(true)
const isChildMode = ref(false)

const isPhoneValid = computed(() => {
  return /^1[3-9]\d{9}$/.test(phone.value)
})

const canLogin = computed(() => {
  if (isChildMode.value) {
    return isPhoneValid.value && agreed.value
  }
  return isPhoneValid.value && isCodeSent.value && code.value.length === 6 && agreed.value
})

let timer = null

const sendCode = () => {
  if (!isPhoneValid.value) {
    uni.showToast({ title: '请输入正确的手机号', icon: 'none' })
    return
  }

  uni.showToast({ title: '验证码已发送', icon: 'success' })
  isCodeSent.value = true

  speakText('验证码已发送，请注意查收')

  timer = setInterval(() => {
    countdown.value--
    if (countdown.value <= 0) {
      clearInterval(timer)
      isCodeSent.value = false
      countdown.value = 60
    }
  }, 1000)
}

const onPhoneInput = () => {
  if (phone.value.length === 11) {
    speakText('手机号输入完成')
  }
}

const handleLogin = () => {
  if (!agreed.value) {
    uni.showToast({ title: '请先阅读并同意用户协议', icon: 'none' })
    speakText('请先阅读并同意用户协议')
    return
  }

  if (!canLogin.value) {
    return
  }

  uni.showLoading({ title: '登录中...' })

  setTimeout(() => {
    uni.hideLoading()

    const userInfo = {
      id: 'user_' + Date.now(),
      phone: phone.value,
      nickname: '用户' + phone.value.slice(-4),
      isChildBind: isChildMode.value
    }

    store.setToken('mock_token_' + Date.now())
    store.setUserInfo(userInfo)

    speakText('登录成功，欢迎回来')

    uni.showToast({ title: '登录成功', icon: 'success' })

    setTimeout(() => {
      router.push('/')
    }, 1000)
  }, 1000)
}

const handleChildRegister = () => {
  isChildMode.value = true
  uni.showModal({
    title: '子女代注册',
    content: '子女代注册功能：子女帮助父母注册账号，绑定后可使用子女代付功能',
    confirmText: '知道了',
    showCancel: false
  })
  speakText('子女代注册模式，点击确定了解详情')
}

const toggleVoice = () => {
  voiceEnabled.value = !voiceEnabled.value
  store.setVoiceEnabled(voiceEnabled.value)
  speakText(voiceEnabled.value ? '语音播报已开启' : '语音播报已关闭')
}

const showAgreement = (type) => {
  uni.showToast({ title: '协议功能开发中', icon: 'none' })
}

const speakText = (text) => {
  if (!voiceEnabled.value) return

  if ('speechSynthesis' in window) {
    const utterance = new SpeechSynthesisUtterance(text)
    utterance.lang = 'zh-CN'
    utterance.rate = 0.8
    speechSynthesis.speak(utterance)
  }
}

onUnmounted(() => {
  if (timer) {
    clearInterval(timer)
  }
})
</script>

<style lang="scss" scoped>
.login-container {
  min-height: 100vh;
  background: linear-gradient(180deg, #FFF8F0 0%, #FFFFFF 100%);
  padding: 24px 16px;
}

.login-header {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 32px 0 24px;
}

.logo {
  width: 80px;
  height: 80px;
  margin-bottom: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;

  img {
    width: 100%;
    height: 100%;
    object-fit: cover;
  }
}

.title {
  font-size: 28px;
  font-weight: bold;
  color: #E64D00;
  margin-bottom: 8px;
}

.subtitle {
  font-size: 16px;
  color: #666666;
}

.login-form {
  background: #FFFFFF;
  border-radius: 12px;
  padding: 24px 16px;
  margin-top: 16px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
}

.form-item {
  margin-bottom: 16px;
  position: relative;
}

.label {
  font-size: 16px;
  color: #333333;
  margin-bottom: 8px;
  font-weight: 500;
  display: block;
}

.input-wrapper {
  position: relative;
}

.input {
  width: 100%;
  height: 48px;
  background: #F8F8F8;
  border-radius: 8px;
  padding: 0 12px;
  font-size: 18px;
  border: 2px solid transparent;
  transition: all 0.3s;
}

.input:focus {
  border-color: #E64D00;
  background: #FFFFFF;
}

.send-btn {
  position: absolute;
  right: 4px;
  top: 50%;
  transform: translateY(-50%);
  background: #E64D00;
  color: #FFFFFF;
  font-size: 14px;
  padding: 8px 12px;
  border-radius: 6px;
}

.send-btn[disabled] {
  background: #CCCCCC;
  color: #FFFFFF;
}

.countdown {
  position: absolute;
  right: 12px;
  top: 50%;
  transform: translateY(-50%);
  font-size: 16px;
  color: #E64D00;
  font-weight: bold;
}

.login-btn {
  width: 100%;
  height: 48px;
  background: linear-gradient(135deg, #E64D00 0%, #FF6B2C 100%);
  color: #FFFFFF;
  font-size: 19px;
  font-weight: bold;
  border-radius: 24px;
  margin-top: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 12px rgba(230, 77, 0, 0.3);
}

.login-btn[disabled] {
  background: #CCCCCC;
  box-shadow: none;
}

.divider {
  display: flex;
  align-items: center;
  margin: 24px 0;
}

.line {
  flex: 1;
  height: 1px;
  background: #E5E5E5;
}

.divider-text {
  padding: 0 12px;
  font-size: 14px;
  color: #999999;
}

.quick-actions {
  display: flex;
  justify-content: center;
}

.action-btn {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 12px 24px;
  background: #F8F8F8;
  border-radius: 8px;
}

.action-btn span {
  font-size: 14px;
  color: #333333;
  margin-top: 6px;
}

.action-icon {
  width: 40px;
  height: 40px;
}

.voice-tip {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 12px;
  margin-top: 16px;
}

.voice-icon-img {
  width: 28px;
  height: 28px;
  margin-right: 6px;
}

.voice-tip span:last-child {
  font-size: 14px;
  color: #E64D00;
}

.agreement {
  margin-top: 16px;
  padding: 0 8px;
}

.agreement-item {
  display: flex;
  align-items: flex-start;
}

.checkbox {
  width: 18px;
  height: 18px;
  border: 2px solid #CCCCCC;
  border-radius: 4px;
  display: inline-block;
  position: relative;
  flex-shrink: 0;
  margin-top: 2px;

  &.checked {
    border-color: #E64D00;
    background: #E64D00;

    &::after {
      content: '✓';
      color: #FFFFFF;
      font-size: 12px;
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
    }
  }
}

.agreement-text {
  font-size: 13px;
  color: #666666;
  line-height: 1.6;
  margin-left: 6px;
}

.link {
  color: #E64D00;
  text-decoration: underline;
}
</style>

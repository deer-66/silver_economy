<template>
  <div class="page-container childbind-container">
    <div class="header">
      <span class="back-btn" @click="goBack">‹</span>
      <span class="title">子女绑定</span>
      <span class="placeholder"></span>
    </div>

    <div class="content">
      <div class="info-card">
        <p class="info-text">绑定子女账号后，子女可以帮您代付订单、查看订单状态，让您购物更方便！</p>
      </div>

      <div class="bind-list">
        <div class="bind-item" v-for="child in childrenList" :key="child.id">
          <div class="child-avatar">{{ child.avatarText }}</div>
          <div class="child-info">
            <span class="child-name">{{ child.name }}</span>
            <span class="child-relation">{{ child.relation }}</span>
          </div>
          <span class="child-status" :class="{ active: child.active }">{{ child.active ? '已绑定' : '待确认' }}</span>
          <button class="unbind-btn" @click="unbindChild(child)">解除</button>
        </div>
      </div>

      <button class="bind-btn" @click="showBindModal">+ 绑定子女</button>
    </div>

    <div class="modal-mask" v-if="showModal" @click.self="closeModal">
      <div class="modal">
        <div class="modal-header">
          <span class="modal-title">绑定子女</span>
          <span class="modal-close" @click="closeModal">×</span>
        </div>
        <div class="modal-body">
          <div class="form-item">
            <label>子女手机号</label>
            <input v-model="bindForm.phone" type="tel" placeholder="请输入子女手机号码" maxlength="11" />
          </div>
          <div class="form-item">
            <label>关系</label>
            <div class="relation-options">
              <span
                class="relation-tag"
                :class="{ active: bindForm.relation === r }"
                v-for="r in relations"
                :key="r"
                @click="bindForm.relation = r"
              >{{ r }}</span>
            </div>
          </div>
        </div>
        <div class="modal-footer">
          <button class="btn secondary" @click="closeModal">取消</button>
          <button class="btn primary" @click="confirmBind">确认绑定</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const childrenList = ref([
  { id: 1, name: '张小明', relation: '儿子', avatarText: '明', active: true },
  { id: 2, name: '张小红', relation: '女儿', avatarText: '红', active: true }
])

const showModal = ref(false)
const bindForm = ref({ phone: '', relation: '儿子' })
const relations = ['儿子', '女儿', '其他']

const goBack = () => {
  router.back()
}

const showBindModal = () => {
  bindForm.value = { phone: '', relation: '儿子' }
  showModal.value = true
}

const closeModal = () => {
  showModal.value = false
}

const confirmBind = () => {
  if (!bindForm.value.phone || bindForm.value.phone.length !== 11) {
    uni.showToast({ title: '请输入正确的手机号', icon: 'none' })
    return
  }

  uni.showLoading({ title: '发送邀请中...' })
  setTimeout(() => {
    uni.hideLoading()
    childrenList.value.push({
      id: Date.now(),
      name: '待确认',
      relation: bindForm.value.relation,
      avatarText: '?',
      active: false
    })
    uni.showToast({ title: '邀请已发送，等待确认', icon: 'success' })
    closeModal()
  }, 1500)
}

const unbindChild = (child) => {
  uni.showModal({
    title: '确认解除',
    content: `确定要解除与${child.name}的绑定吗？`,
    success: (res) => {
      if (res.confirm) {
        const index = childrenList.value.findIndex(c => c.id === child.id)
        if (index > -1) {
          childrenList.value.splice(index, 1)
        }
        uni.showToast({ title: '已解除绑定', icon: 'success' })
      }
    }
  })
}
</script>

<style lang="scss" scoped>
.childbind-container {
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

.info-card {
  background: #FFF7F0;
  border-radius: 8px;
  padding: 14px;
  margin-bottom: 16px;
}

.info-text {
  font-size: 14px;
  color: #E64D00;
  line-height: 1.6;
}

.bind-list {
  margin-bottom: 20px;
}

.bind-item {
  display: flex;
  align-items: center;
  background: #FFFFFF;
  border-radius: 8px;
  padding: 12px;
  margin-bottom: 10px;
}

.child-avatar {
  width: 40px;
  height: 40px;
  border-radius: 20px;
  background: #E64D00;
  color: #FFFFFF;
  font-size: 16px;
  font-weight: bold;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 12px;
}

.child-info {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.child-name {
  font-size: 16px;
  font-weight: bold;
  color: #333333;
}

.child-relation {
  font-size: 13px;
  color: #999999;
}

.child-status {
  font-size: 13px;
  color: #999999;
  margin: 0 12px;

  &.active {
    color: #4CD964;
  }
}

.unbind-btn {
  padding: 6px 12px;
  background: #F5F5F5;
  color: #999999;
  font-size: 13px;
  border-radius: 12px;
}

.bind-btn {
  width: 100%;
  height: 48px;
  background: #FFFFFF;
  color: #E64D00;
  font-size: 16px;
  border-radius: 24px;
  border: 1px dashed #E64D00;
}

.modal-mask {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 999;
}

.modal {
  width: 90%;
  max-width: 400px;
  background: #FFFFFF;
  border-radius: 12px;
  overflow: hidden;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px;
  border-bottom: 1px solid #F5F5F5;
}

.modal-title {
  font-size: 17px;
  font-weight: bold;
  color: #333333;
}

.modal-close {
  font-size: 24px;
  color: #999999;
}

.modal-body {
  padding: 16px;
}

.form-item {
  margin-bottom: 14px;
}

.form-item label {
  display: block;
  font-size: 14px;
  color: #333333;
  margin-bottom: 6px;
}

.form-item input {
  width: 100%;
  padding: 10px 12px;
  background: #F8F8F8;
  border-radius: 6px;
  font-size: 14px;
  border: 1px solid transparent;
}

.form-item input:focus {
  border-color: #E64D00;
  background: #FFFFFF;
}

.relation-options {
  display: flex;
  gap: 8px;
}

.relation-tag {
  padding: 8px 16px;
  background: #F5F5F5;
  color: #666666;
  font-size: 14px;
  border-radius: 16px;

  &.active {
    background: #E64D00;
    color: #FFFFFF;
  }
}

.modal-footer {
  display: flex;
  gap: 12px;
  padding: 16px;
  border-top: 1px solid #F5F5F5;
}

.btn {
  flex: 1;
  padding: 10px;
  border-radius: 20px;
  font-size: 15px;

  &.secondary {
    background: #F5F5F5;
    color: #666666;
  }

  &.primary {
    background: #E64D00;
    color: #FFFFFF;
  }
}
</style>

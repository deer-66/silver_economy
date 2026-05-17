<template>
  <div class="page-container aftersales-container">
    <div class="header">
      <span class="back-btn" @click="goBack">‹</span>
      <span class="title">售后申请</span>
      <span class="placeholder"></span>
    </div>

    <div class="content">
      <div class="tabs">
        <div
          class="tab-item"
          :class="{ active: activeTab === item.value }"
          v-for="item in tabs"
          :key="item.value"
          @click="activeTab = item.value"
        >
          {{ item.label }}
        </div>
      </div>

      <div class="apply-form" v-if="activeTab === 'apply'">
        <div class="form-item">
          <label>关联订单</label>
          <select v-model="formData.orderId">
            <option value="">请选择订单</option>
            <option v-for="order in orders" :key="order.id" :value="order.id">
              {{ order.orderId }} - {{ order.name }}
            </option>
          </select>
        </div>
        <div class="form-item">
          <label>售后类型</label>
          <div class="type-options">
            <span
              class="type-tag"
              :class="{ active: formData.type === t.value }"
              v-for="t in afterTypes"
              :key="t.value"
              @click="formData.type = t.value"
            >{{ t.label }}</span>
          </div>
        </div>
        <div class="form-item">
          <label>售后原因</label>
          <textarea v-model="formData.reason" placeholder="请详细描述售后原因" rows="4"></textarea>
        </div>
        <div class="form-item">
          <label>上传凭证</label>
          <div class="upload-area">
            <div class="upload-btn">+</div>
            <span class="upload-hint">上传照片或视频</span>
          </div>
        </div>
        <button class="submit-btn" @click="submitApply">提交申请</button>
      </div>

      <div class="record-list" v-else>
        <div class="record-card" v-for="record in records" :key="record.id">
          <div class="record-header">
            <span class="record-order">订单号：{{ record.orderId }}</span>
            <span class="record-status" :style="{ color: record.statusColor }">{{ record.status }}</span>
          </div>
          <div class="record-body">
            <span class="record-type">{{ record.type }}</span>
            <span class="record-time">{{ record.time }}</span>
          </div>
          <div class="record-reason">{{ record.reason }}</div>
        </div>
        <div v-if="records.length === 0" class="empty-state">
          <span class="empty-text">暂无售后记录</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const tabs = [
  { label: '申请售后', value: 'apply' },
  { label: '售后记录', value: 'records' }
]

const activeTab = ref('apply')

const orders = ref([
  { id: 1, orderId: '20260510004', name: '氨糖软骨素 x2' },
  { id: 2, orderId: '20260508005', name: '智能血压计 x1' },
  { id: 3, orderId: '20260514003', name: '便携式制氧机 x1' }
])

const afterTypes = [
  { label: '退货退款', value: 'return' },
  { label: '换货', value: 'exchange' },
  { label: '仅退款', value: 'refund' },
  { label: '维修', value: 'repair' }
]

const formData = ref({ orderId: '', type: 'return', reason: '' })

const records = ref([
  { id: 1, orderId: '20260508005', status: '退款中', statusColor: '#E64D00', type: '退货退款', time: '2026-05-12', reason: '商品尺寸不合适，申请退货' },
  { id: 2, orderId: '20260420010', status: '已完成', statusColor: '#4CD964', type: '换货', time: '2026-04-25', reason: '商品有轻微划痕，申请换货' }
])

const goBack = () => {
  router.back()
}

const submitApply = () => {
  if (!formData.value.orderId) {
    uni.showToast({ title: '请选择关联订单', icon: 'none' })
    return
  }
  if (!formData.value.reason) {
    uni.showToast({ title: '请填写售后原因', icon: 'none' })
    return
  }

  uni.showLoading({ title: '提交中...' })
  setTimeout(() => {
    uni.hideLoading()
    uni.showToast({ title: '申请已提交', icon: 'success' })
    formData.value = { orderId: '', type: 'return', reason: '' }
  }, 1000)
}
</script>

<style lang="scss" scoped>
.aftersales-container {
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

.tabs {
  display: flex;
  background: #FFFFFF;
  border-radius: 8px;
  margin-bottom: 16px;
  overflow: hidden;
}

.tab-item {
  flex: 1;
  padding: 12px;
  text-align: center;
  font-size: 15px;
  color: #666666;

  &.active {
    color: #FFFFFF;
    background: #E64D00;
  }
}

.apply-form {
  background: #FFFFFF;
  border-radius: 8px;
  padding: 16px;
}

.form-item {
  margin-bottom: 16px;
}

.form-item label {
  display: block;
  font-size: 15px;
  font-weight: bold;
  color: #333333;
  margin-bottom: 8px;
}

.form-item select,
.form-item textarea {
  width: 100%;
  padding: 10px 12px;
  background: #F8F8F8;
  border-radius: 6px;
  font-size: 14px;
  border: 1px solid transparent;
}

.form-item select:focus,
.form-item textarea:focus {
  border-color: #E64D00;
  background: #FFFFFF;
}

.type-options {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.type-tag {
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

.upload-area {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 20px;
  background: #F8F8F8;
  border-radius: 8px;
  border: 1px dashed #CCCCCC;
}

.upload-btn {
  width: 40px;
  height: 40px;
  line-height: 40px;
  text-align: center;
  font-size: 24px;
  color: #999999;
  margin-bottom: 8px;
}

.upload-hint {
  font-size: 13px;
  color: #999999;
}

.submit-btn {
  width: 100%;
  height: 48px;
  background: #E64D00;
  color: #FFFFFF;
  font-size: 17px;
  font-weight: bold;
  border-radius: 24px;
  margin-top: 8px;
}

.record-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.record-card {
  background: #FFFFFF;
  border-radius: 8px;
  padding: 14px;
}

.record-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 8px;
}

.record-order {
  font-size: 13px;
  color: #999999;
}

.record-status {
  font-size: 14px;
  font-weight: bold;
}

.record-body {
  display: flex;
  justify-content: space-between;
  margin-bottom: 8px;
}

.record-type {
  font-size: 15px;
  color: #333333;
  font-weight: bold;
}

.record-time {
  font-size: 13px;
  color: #999999;
}

.record-reason {
  font-size: 14px;
  color: #666666;
  line-height: 1.5;
}

.empty-state {
  text-align: center;
  padding: 60px 0;
}

.empty-text {
  font-size: 15px;
  color: #999999;
}
</style>

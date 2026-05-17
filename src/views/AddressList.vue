<template>
  <div class="page-container address-container">
    <div class="header">
      <span class="back-btn" @click="goBack">‹</span>
      <span class="title">收货地址</span>
      <span class="add-btn" @click="showAddForm">+ 新增</span>
    </div>

    <div class="address-list">
      <div
        class="address-card"
        :class="{ default: address.isDefault }"
        v-for="address in addressList"
        :key="address.id"
      >
        <div class="address-top">
          <span class="tag" v-if="address.isDefault">默认</span>
          <span class="name">{{ address.name }}</span>
          <span class="phone">{{ address.phone }}</span>
        </div>
        <div class="address-detail">
          {{ address.province }} {{ address.city }} {{ address.district }} {{ address.detail }}
        </div>
        <div class="address-actions">
          <span class="action" @click="editAddress(address)">编辑</span>
          <span class="action" @click="deleteAddress(address)">删除</span>
          <span class="action" v-if="!address.isDefault" @click="setDefault(address)">设为默认</span>
        </div>
      </div>

      <div v-if="addressList.length === 0" class="empty-state">
        <svg class="empty-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5a2.5 2.5 0 1 1 0-5 2.5 2.5 0 0 1 0 5z" fill="#CCCCCC"/>
        </svg>
        <span class="empty-text">暂无收货地址</span>
        <button class="add-address-btn" @click="showAddForm">添加地址</button>
      </div>
    </div>

    <div class="modal-mask" v-if="showForm" @click.self="closeForm">
      <div class="modal">
        <div class="modal-header">
          <span class="modal-title">{{ isEdit ? '编辑地址' : '新增地址' }}</span>
          <span class="modal-close" @click="closeForm">×</span>
        </div>
        <div class="modal-body">
          <div class="form-item">
            <label>收货人</label>
            <input v-model="formData.name" placeholder="请输入收货人姓名" />
          </div>
          <div class="form-item">
            <label>手机号</label>
            <input v-model="formData.phone" type="tel" placeholder="请输入手机号码" maxlength="11" />
          </div>
          <div class="form-item">
            <label>所在地区</label>
            <input v-model="formData.region" placeholder="省/市/区" />
          </div>
          <div class="form-item">
            <label>详细地址</label>
            <textarea v-model="formData.detail" placeholder="街道、楼牌号等" rows="3"></textarea>
          </div>
          <div class="form-item">
            <label class="checkbox-item">
              <span class="checkbox" :class="{ checked: formData.isDefault }" @click="formData.isDefault = !formData.isDefault"></span>
              设为默认地址
            </label>
          </div>
        </div>
        <div class="modal-footer">
          <button class="btn secondary" @click="closeForm">取消</button>
          <button class="btn primary" @click="saveAddress">保存</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const addressList = ref([
  { id: 1, name: '张阿姨', phone: '138****8888', province: '北京市', city: '北京市', district: '朝阳区', detail: '建国路88号XX小区3号楼2单元501', isDefault: true },
  { id: 2, name: '张大爷', phone: '139****6666', province: '北京市', city: '北京市', district: '海淀区', detail: '中关村大街10号XX花园2号楼801', isDefault: false }
])

const showForm = ref(false)
const isEdit = ref(false)
const editingId = ref(null)

const formData = ref({
  name: '',
  phone: '',
  region: '',
  detail: '',
  isDefault: false
})

const goBack = () => {
  router.back()
}

const showAddForm = () => {
  isEdit.value = false
  editingId.value = null
  formData.value = { name: '', phone: '', region: '', detail: '', isDefault: false }
  showForm.value = true
}

const closeForm = () => {
  showForm.value = false
}

const saveAddress = () => {
  if (!formData.value.name || !formData.value.phone || !formData.value.detail) {
    uni.showToast({ title: '请填写完整信息', icon: 'none' })
    return
  }

  if (isEdit.value) {
    const index = addressList.value.findIndex(a => a.id === editingId.value)
    if (index > -1) {
      addressList.value[index] = { ...addressList.value[index], ...formData.value }
    }
  } else {
    const newAddress = {
      id: Date.now(),
      ...formData.value,
      province: '',
      city: '',
      district: ''
    }
    addressList.value.unshift(newAddress)
  }

  uni.showToast({ title: '保存成功', icon: 'success' })
  closeForm()
}

const editAddress = (address) => {
  isEdit.value = true
  editingId.value = address.id
  formData.value = {
    name: address.name,
    phone: address.phone,
    region: `${address.province} ${address.city} ${address.district}`,
    detail: address.detail,
    isDefault: address.isDefault
  }
  showForm.value = true
}

const deleteAddress = (address) => {
  uni.showModal({
    title: '确认删除',
    content: `确定要删除${address.name}的地址吗？`,
    success: (res) => {
      if (res.confirm) {
        const index = addressList.value.findIndex(a => a.id === address.id)
        if (index > -1) {
          addressList.value.splice(index, 1)
        }
        uni.showToast({ title: '已删除', icon: 'success' })
      }
    }
  })
}

const setDefault = (address) => {
  addressList.value.forEach(a => {
    a.isDefault = a.id === address.id
  })
  uni.showToast({ title: '已设为默认地址', icon: 'success' })
}
</script>

<style lang="scss" scoped>
.address-container {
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

.add-btn {
  font-size: 14px;
  color: #E64D00;
}

.address-list {
  padding: 12px;
}

.address-card {
  background: #FFFFFF;
  border-radius: 8px;
  padding: 12px;
  margin-bottom: 10px;

  &.default {
    border: 1px solid #E64D00;
  }
}

.address-top {
  display: flex;
  align-items: center;
  margin-bottom: 8px;
}

.tag {
  background: #E64D00;
  color: #FFFFFF;
  font-size: 11px;
  padding: 2px 6px;
  border-radius: 3px;
  margin-right: 8px;
}

.name {
  font-size: 16px;
  font-weight: bold;
  color: #333333;
  margin-right: 12px;
}

.phone {
  font-size: 14px;
  color: #666666;
}

.address-detail {
  font-size: 14px;
  color: #333333;
  line-height: 1.6;
  margin-bottom: 10px;
}

.address-actions {
  display: flex;
  gap: 16px;
  justify-content: flex-end;
}

.action {
  font-size: 13px;
  color: #666666;
}

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 60px 0;
}

.empty-icon {
  width: 80px;
  height: 80px;
  margin-bottom: 12px;
}

.empty-text {
  font-size: 15px;
  color: #999999;
  margin-bottom: 16px;
}

.add-address-btn {
  padding: 10px 24px;
  background: #E64D00;
  color: #FFFFFF;
  font-size: 14px;
  border-radius: 20px;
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

.form-item input,
.form-item textarea {
  width: 100%;
  padding: 10px 12px;
  background: #F8F8F8;
  border-radius: 6px;
  font-size: 14px;
  border: 1px solid transparent;
}

.form-item input:focus,
.form-item textarea:focus {
  border-color: #E64D00;
  background: #FFFFFF;
}

.checkbox-item {
  display: flex;
  align-items: center;
}

.checkbox {
  width: 18px;
  height: 18px;
  border: 2px solid #CCCCCC;
  border-radius: 4px;
  display: inline-block;
  position: relative;
  margin-right: 8px;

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

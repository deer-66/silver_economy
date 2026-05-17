<template>
  <div class="page-container order-container">
    <div class="header">
      <span class="back-btn" @click="goBack">‹</span>
      <span class="title">{{ pageTitle }}</span>
      <span class="placeholder"></span>
    </div>

    <div class="tabs">
      <div
        class="tab-item"
        :class="{ active: activeTab === item.value }"
        v-for="item in tabs"
        :key="item.value"
        @click="switchTab(item.value)"
      >
        <span class="tab-text">{{ item.label }}</span>
      </div>
    </div>

    <div class="order-list">
      <div
        class="order-card"
        v-for="order in filteredOrders"
        :key="order.id"
      >
        <div class="order-header">
          <span class="order-id">订单号：{{ order.orderId }}</span>
          <span class="order-status" :style="{ color: order.statusColor }">{{ order.status }}</span>
        </div>
        <div class="order-items">
          <div
            class="order-item"
            v-for="item in order.items"
            :key="item.id"
          >
            <div class="item-image-wrapper">
              <img class="item-image" :src="item.image" :alt="item.name" />
            </div>
            <div class="item-info">
              <span class="item-name">{{ item.name }}</span>
              <span class="item-spec">{{ item.spec || '' }}</span>
              <span class="item-count">x{{ item.quantity }}</span>
            </div>
          </div>
        </div>
        <div class="order-footer">
          <span class="order-total">共{{ order.totalCount }}件 合计¥{{ order.totalPrice }}</span>
          <div class="order-actions">
            <button class="action-btn secondary" @click="viewDetail(order)">查看详情</button>
            <button class="action-btn primary" v-if="order.primaryAction" @click="handleAction(order)">
              {{ order.primaryAction }}
            </button>
          </div>
        </div>
      </div>

      <div v-if="filteredOrders.length === 0" class="empty-state">
        <svg class="empty-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M7 18c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2zm10 0c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2zM7.16 14.26l.04-.12.94-1.7h7.45c.75 0 1.41-.41 1.75-1.03l3.58-6.49A1 1 0 0 0 20.04 4H5.21l-.94-2H1v2h2l3.6 7.59-1.35 2.44C4.52 15.37 5.48 17 7 17h12v-2H7.42c-.13 0-.25-.11-.25-.25z" fill="#CCCCCC"/>
        </svg>
        <span class="empty-text">暂无订单</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()

const tabs = [
  { label: '全部', value: 'all' },
  { label: '待付款', value: 'pending-pay' },
  { label: '待发货', value: 'pending-ship' },
  { label: '待收货', value: 'pending-receive' },
  { label: '已完成', value: 'completed' },
  { label: '退款', value: 'refund' }
]

const activeTab = ref(route.query.status || 'all')

const pageTitle = computed(() => {
  const tab = tabs.find(t => t.value === activeTab.value)
  return tab ? tab.label : '我的订单'
})

const mockOrders = ref([
  {
    id: 1,
    orderId: '20260516001',
    status: '待付款',
    statusColor: '#E64D00',
    primaryAction: '去付款',
    items: [
      { id: 1, name: '智能健康手环Pro', spec: '黑色', quantity: 1, price: 299, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20health%20fitness%20band%20wristband%2C%20product%20photography%2C%20blue%20gradient%20background&image_size=square_hd' },
      { id: 2, name: '老年人营养奶粉', spec: '高钙低糖 800g', quantity: 2, price: 168, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=elderly%20nutrition%20milk%20powder%20can%20packaging%2C%20product%20photography%2C%20warm%20orange%20background&image_size=square_hd' }
    ],
    totalCount: 3,
    totalPrice: 635,
    type: 'pending-pay'
  },
  {
    id: 2,
    orderId: '20260515002',
    status: '待发货',
    statusColor: '#4A90D9',
    primaryAction: '催发货',
    items: [
      { id: 3, name: '智能跌倒检测器', spec: '白色', quantity: 1, price: 399, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20fall%20detector%20safety%20device%2C%20product%20photography%2C%20pink%20gradient%20background&image_size=square_hd' }
    ],
    totalCount: 1,
    totalPrice: 399,
    type: 'pending-ship'
  },
  {
    id: 3,
    orderId: '20260514003',
    status: '待收货',
    statusColor: '#52C41A',
    primaryAction: '查看物流',
    items: [
      { id: 4, name: '便携式制氧机', spec: '家用款', quantity: 1, price: 1299, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=portable%20oxygen%20concentrator%20machine%2C%20product%20photography%2C%20cyan%20gradient%20background&image_size=square_hd' }
    ],
    totalCount: 1,
    totalPrice: 1299,
    type: 'pending-receive'
  },
  {
    id: 4,
    orderId: '20260510004',
    status: '已完成',
    statusColor: '#666666',
    primaryAction: '申请售后',
    items: [
      { id: 5, name: '氨糖软骨素', spec: '60粒', quantity: 2, price: 228, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=glucosamine%20chondroitin%20supplement%20bottle%2C%20product%20photography%2C%20green%20background&image_size=square_hd' },
      { id: 6, name: '西洋参含片', spec: '100g', quantity: 1, price: 168, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=american%20ginseng%20tablets%20supplement%2C%20product%20photography%2C%20fresh%20green%20background&image_size=square_hd' }
    ],
    totalCount: 3,
    totalPrice: 624,
    type: 'completed'
  },
  {
    id: 5,
    orderId: '20260508005',
    status: '退款中',
    statusColor: '#FF3B30',
    primaryAction: '查看详情',
    items: [
      { id: 7, name: '智能血压计', spec: '臂式', quantity: 1, price: 199, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20blood%20pressure%20monitor%20device%2C%20product%20photography%2C%20blue%20background&image_size=square_hd' }
    ],
    totalCount: 1,
    totalPrice: 199,
    type: 'refund'
  }
])

const filteredOrders = computed(() => {
  if (activeTab.value === 'all') {
    return mockOrders.value
  }
  return mockOrders.value.filter(order => order.type === activeTab.value)
})

const goBack = () => {
  router.back()
}

const switchTab = (value) => {
  activeTab.value = value
}

const viewDetail = (order) => {
  uni.showToast({ title: '订单详情开发中', icon: 'none' })
}

const handleAction = (order) => {
  uni.showToast({ title: `${order.primaryAction}功能开发中`, icon: 'none' })
}
</script>

<style lang="scss" scoped>
.order-container {
  min-height: 100vh;
  background: #F8F8F8;
  padding-bottom: 20px;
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

.tabs {
  display: flex;
  background: #FFFFFF;
  overflow-x: auto;
  margin-bottom: 8px;

  &::-webkit-scrollbar {
    display: none;
  }
}

.tab-item {
  flex: 1;
  padding: 12px 8px;
  text-align: center;
  position: relative;
  white-space: nowrap;

  &.active {
    color: #E64D00;

    .tab-text {
      color: #E64D00;
    }

    &::after {
      content: '';
      position: absolute;
      bottom: 0;
      left: 50%;
      transform: translateX(-50%);
      width: 24px;
      height: 2px;
      background: #E64D00;
    }
  }
}

.tab-text {
  font-size: 15px;
  color: #666666;
}

.order-list {
  padding: 0 12px;
}

.order-card {
  background: #FFFFFF;
  border-radius: 8px;
  padding: 12px;
  margin-bottom: 10px;
}

.order-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 10px;
  border-bottom: 1px solid #F5F5F5;
}

.order-id {
  font-size: 13px;
  color: #999999;
}

.order-status {
  font-size: 14px;
  font-weight: bold;
}

.order-items {
  padding: 10px 0;
}

.order-item {
  display: flex;
  margin-bottom: 8px;

  &:last-child {
    margin-bottom: 0;
  }
}

.item-image-wrapper {
  width: 60px;
  height: 60px;
  border-radius: 4px;
  overflow: hidden;
  flex-shrink: 0;
}

.item-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.item-info {
  flex: 1;
  margin-left: 8px;
  display: flex;
  flex-direction: column;
}

.item-name {
  font-size: 14px;
  color: #333333;
  margin-bottom: 4px;
}

.item-spec {
  font-size: 12px;
  color: #999999;
  margin-bottom: 4px;
}

.item-count {
  font-size: 12px;
  color: #999999;
  text-align: right;
  margin-top: auto;
}

.order-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 10px;
  border-top: 1px solid #F5F5F5;
}

.order-total {
  font-size: 14px;
  color: #333333;
}

.order-actions {
  display: flex;
  gap: 8px;
}

.action-btn {
  padding: 6px 14px;
  border-radius: 12px;
  font-size: 13px;

  &.secondary {
    background: #F5F5F5;
    color: #666666;
  }

  &.primary {
    background: #E64D00;
    color: #FFFFFF;
  }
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
}
</style>

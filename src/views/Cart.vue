<template>
  <div class="page-container cart-container">
    <div class="header" v-if="cartList.length > 0">
      <span class="title">购物车({{ cartCount }})</span>
      <span class="edit-btn" @click="toggleEditMode">{{ isEditMode ? '完成' : '编辑' }}</span>
    </div>

    <div v-if="cartList.length === 0" class="empty-state">
      <img class="empty-icon" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=empty%20shopping%20cart%20illustration%2C%20flat%20design%2C%20gray%20color%2C%20clean%20background&image_size=square_hd" alt="空购物车" />
      <span class="empty-title">购物车还是空的</span>
      <span class="empty-desc">快去挑选心仪的商品吧</span>
      <button class="go-shop-btn" @click="goHome">去逛逛</button>
    </div>

    <div v-else class="content">
      <div class="cart-item" v-for="item in cartList" :key="item.id">
        <div class="item-check" @click="onItemCheck(item)">
          <span class="checkbox" :class="{ checked: item.checked }"></span>
        </div>
        <div class="item-image" @click="goToProduct(item)">
          <img class="item-img" :src="item.image" :alt="item.name" />
        </div>
        <div class="item-info">
          <span class="item-name">{{ item.name }}</span>
          <span class="item-spec">{{ item.spec || '' }}</span>
          <div class="item-bottom">
            <span class="item-price">¥{{ item.price }}</span>
            <div class="quantity-control">
              <button class="qty-btn" @click="changeQuantity(item, -1)">-</button>
              <span class="qty-text">{{ item.quantity }}</span>
              <button class="qty-btn" @click="changeQuantity(item, 1)">+</button>
            </div>
          </div>
        </div>
        <button v-if="isEditMode" class="delete-btn" @click="removeItem(item)">删除</button>
      </div>

      <div class="recommend-section">
        <span class="section-title">为你推荐</span>
        <div class="recommend-list">
          <div class="recommend-item" v-for="product in recommendations" :key="product.id" @click="goToProduct(product)">
            <div class="recommend-image">
              <img class="recommend-img" :src="product.image" :alt="product.name" />
            </div>
            <span class="recommend-name">{{ product.name }}</span>
            <span class="recommend-price">¥{{ product.price }}</span>
          </div>
        </div>
      </div>
    </div>

    <div class="footer" v-if="cartList.length > 0">
      <div class="all-check" @click="toggleAllCheck">
        <span class="checkbox" :class="{ checked: isAllChecked }"></span>
        <span class="all-text">全选</span>
      </div>
      <div class="total-section">
        <span class="total-label">合计：</span>
        <span class="total-price">¥{{ totalPrice.toFixed(2) }}</span>
      </div>
      <button class="checkout-btn" @click="goCheckout" :disabled="checkedItems.length === 0">
        结算({{ checkedItems.length }})
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useStore } from '../store'

const router = useRouter()
const store = useStore()
const isEditMode = ref(false)

const cartList = ref([
  {
    id: 1,
    name: '智能健康手环Pro',
    spec: '黑色',
    price: 299,
    quantity: 1,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20health%20fitness%20band%20wristband%2C%20product%20photography%2C%20blue%20gradient%20background&image_size=square_hd',
    checked: false
  },
  {
    id: 2,
    name: '老年人营养奶粉',
    spec: '高钙低糖 800g',
    price: 168,
    quantity: 2,
    image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=elderly%20nutrition%20milk%20powder%20can%20packaging%2C%20product%20photography%2C%20warm%20orange%20background&image_size=square_hd',
    checked: true
  }
])

const recommendations = ref([
  { id: 3, name: '氨糖软骨素', price: 228, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=glucosamine%20chondroitin%20supplement%20bottle%2C%20product%20photography%2C%20green%20background&image_size=square_hd' },
  { id: 4, name: '智能跌倒检测器', price: 399, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=smart%20fall%20detector%20safety%20device%2C%20product%20photography%2C%20pink%20gradient%20background&image_size=square_hd' },
  { id: 5, name: '防滑沐浴椅', price: 168, image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=anti-slip%20shower%20chair%20bathroom%20safety%20seat%2C%20product%20photography%2C%20cyan%20background&image_size=square_hd' }
])

const cartCount = computed(() => cartList.value.reduce((sum, item) => sum + item.quantity, 0))

const checkedItems = computed(() => cartList.value.filter(item => item.checked))

const totalPrice = computed(() => checkedItems.value.reduce((sum, item) => sum + item.price * item.quantity, 0))

const isAllChecked = computed(() => cartList.value.length > 0 && cartList.value.every(item => item.checked))

const toggleEditMode = () => {
  isEditMode.value = !isEditMode.value
}

const onItemCheck = (item) => {
  item.checked = !item.checked
}

const toggleAllCheck = () => {
  const newChecked = !isAllChecked.value
  cartList.value.forEach(item => {
    item.checked = newChecked
  })
}

const changeQuantity = (item, delta) => {
  const newQty = item.quantity + delta
  if (newQty <= 0) {
    removeItem(item)
    return
  }
  item.quantity = newQty
  store.updateCartQuantity(item.id, newQty)
}

const removeItem = (item) => {
  uni.showModal({
    title: '确认删除',
    content: `确定要删除${item.name}吗？`,
    success: (res) => {
      if (res.confirm) {
        store.removeFromCart(item.id)
        const index = cartList.value.findIndex(i => i.id === item.id)
        if (index > -1) {
          cartList.value.splice(index, 1)
        }
        uni.showToast({ title: '已删除', icon: 'success' })
      }
    }
  })
}

const goHome = () => {
  router.push('/')
}

const goToProduct = (product) => {
  uni.showToast({ title: '商品详情开发中', icon: 'none' })
}

const goCheckout = () => {
  uni.showToast({ title: '支付功能开发中', icon: 'none' })
}
</script>

<style lang="scss" scoped>
.cart-container {
  min-height: 100vh;
  background: #F8F8F8;
  padding-bottom: 60px;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  background: #FFFFFF;
}

.title {
  font-size: 18px;
  font-weight: bold;
  color: #333333;
}

.edit-btn {
  font-size: 14px;
  color: #E64D00;
}

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding-top: 100px;
}

.empty-icon {
  width: 160px;
  height: 160px;
  margin-bottom: 16px;
}

.empty-title {
  font-size: 18px;
  font-weight: bold;
  color: #333333;
  margin-bottom: 8px;
}

.empty-desc {
  font-size: 14px;
  color: #999999;
  margin-bottom: 24px;
}

.go-shop-btn {
  width: 150px;
  height: 44px;
  line-height: 44px;
  background: #E64D00;
  color: #FFFFFF;
  font-size: 16px;
  border-radius: 22px;
}

.content {
  padding: 12px 16px;
}

.cart-item {
  display: flex;
  align-items: center;
  background: #FFFFFF;
  border-radius: 8px;
  padding: 12px;
  margin-bottom: 10px;
}

.item-check {
  margin-right: 8px;
}

.checkbox {
  width: 20px;
  height: 20px;
  border: 2px solid #CCCCCC;
  border-radius: 50%;
  display: inline-block;
  position: relative;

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

.item-image {
  width: 90px;
  height: 90px;
  border-radius: 6px;
  overflow: hidden;
  margin-right: 10px;
  flex-shrink: 0;
}

.item-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.item-info {
  flex: 1;
}

.item-name {
  font-size: 15px;
  font-weight: bold;
  color: #333333;
  display: block;
  margin-bottom: 4px;
}

.item-spec {
  font-size: 12px;
  color: #999999;
  display: block;
  margin-bottom: 8px;
}

.item-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.item-price {
  font-size: 17px;
  font-weight: bold;
  color: #E64D00;
}

.quantity-control {
  display: flex;
  align-items: center;
  background: #F5F5F5;
  border-radius: 12px;
}

.qty-btn {
  width: 24px;
  height: 24px;
  line-height: 24px;
  text-align: center;
  font-size: 16px;
  background: transparent;
  padding: 0;
}

.qty-text {
  width: 30px;
  text-align: center;
  font-size: 14px;
  font-weight: bold;
}

.delete-btn {
  width: 50px;
  height: 30px;
  line-height: 30px;
  background: #FF3B30;
  color: #FFFFFF;
  font-size: 12px;
  border-radius: 15px;
  margin-left: 8px;
}

.recommend-section {
  margin-top: 24px;
}

.section-title {
  font-size: 16px;
  font-weight: bold;
  color: #333333;
  margin-bottom: 12px;
  display: block;
}

.recommend-list {
  display: flex;
  gap: 10px;
  overflow-x: auto;

  &::-webkit-scrollbar {
    display: none;
  }
}

.recommend-item {
  min-width: 100px;
  background: #FFFFFF;
  border-radius: 8px;
  padding: 10px;
  display: flex;
  flex-direction: column;
  align-items: center;
  flex-shrink: 0;
}

.recommend-image {
  width: 70px;
  height: 70px;
  border-radius: 6px;
  overflow: hidden;
  margin-bottom: 6px;
}

.recommend-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.recommend-name {
  font-size: 13px;
  color: #333333;
  margin-bottom: 4px;
}

.recommend-price {
  font-size: 14px;
  font-weight: bold;
  color: #E64D00;
}

.footer {
  position: fixed;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 100%;
  max-width: 750px;
  display: flex;
  align-items: center;
  background: #FFFFFF;
  padding: 10px 16px;
  box-shadow: 0 -2px 8px rgba(0, 0, 0, 0.06);
  z-index: 99;
}

.all-check {
  display: flex;
  align-items: center;
  margin-right: 10px;
}

.all-text {
  font-size: 14px;
  color: #333333;
  margin-left: 4px;
}

.total-section {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: flex-end;
}

.total-label {
  font-size: 14px;
  color: #333333;
}

.total-price {
  font-size: 19px;
  font-weight: bold;
  color: #E64D00;
}

.checkout-btn {
  width: 120px;
  height: 40px;
  line-height: 40px;
  background: #E64D00;
  color: #FFFFFF;
  font-size: 16px;
  border-radius: 20px;
  text-align: center;
  margin-left: 10px;
}

.checkout-btn[disabled] {
  background: #CCCCCC;
}
</style>

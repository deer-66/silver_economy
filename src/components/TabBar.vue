<template>
  <nav class="tab-bar">
    <router-link to="/" class="tab-item" :class="{ active: route.path === '/' }">
      <img class="tab-icon" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=home%20house%20icon%2C%20flat%20design%2C%20simple%20clean%20style&image_size=square_hd" alt="首页" />
      <span class="tab-text">首页</span>
    </router-link>
    <router-link to="/category" class="tab-item" :class="{ active: route.path === '/category' }">
      <img class="tab-icon" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=category%20grid%20menu%20icon%2C%20flat%20design%2C%20simple%20clean%20style&image_size=square_hd" alt="分类" />
      <span class="tab-text">分类</span>
    </router-link>
    <router-link to="/cart" class="tab-item" :class="{ active: route.path === '/cart' }">
      <img class="tab-icon" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=shopping%20cart%20icon%2C%20flat%20design%2C%20simple%20clean%20style&image_size=square_hd" alt="购物车" />
      <span class="tab-text">购物车</span>
      <span class="cart-badge" v-if="cartCount > 0">{{ cartCount }}</span>
    </router-link>
    <router-link to="/profile" class="tab-item" :class="{ active: route.path === '/profile' }">
      <img class="tab-icon" src="https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=user%20profile%20avatar%20icon%2C%20flat%20design%2C%20simple%20clean%20style&image_size=square_hd" alt="我的" />
      <span class="tab-text">我的</span>
    </router-link>
  </nav>
</template>

<script setup>
import { useRoute } from 'vue-router'
import { useStore } from '../store'

const route = useRoute()
const store = useStore()
const cartCount = store.cartCount
</script>

<style lang="scss" scoped>
.tab-bar {
  position: fixed;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 100%;
  max-width: 750px;
  display: flex;
  background: #FFFFFF;
  border-top: 1px solid #E5E5E5;
  z-index: 1000;
  padding-bottom: env(safe-area-inset-bottom, 0);
}

.tab-item {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 8px 0;
  position: relative;
  text-decoration: none;
  color: #999999;
  transition: color 0.2s;

  &.active {
    color: $primary-color;
  }
}

.tab-icon {
  width: 26px;
  height: 26px;
  margin-bottom: 2px;
}

.tab-text {
  font-size: 11px;
}

.cart-badge {
  position: absolute;
  top: 4px;
  right: 50%;
  margin-right: -24px;
  min-width: 18px;
  height: 18px;
  line-height: 18px;
  background: $danger-color;
  color: #FFFFFF;
  font-size: 10px;
  text-align: center;
  border-radius: 9px;
  padding: 0 4px;
}
</style>

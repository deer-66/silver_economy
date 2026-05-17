import { defineStore } from 'pinia'

export const useStore = defineStore('main', {
  state: () => ({
    userInfo: null,
    token: null,
    isElderlyMode: true,
    voiceEnabled: true,
    cartList: [],
    orderList: [],
    healthData: null,
    addressList: [],
    merchantInfo: null
  }),

  getters: {
    isLoggedIn: (state) => !!state.token,
    cartCount: (state) => state.cartList.reduce((sum, item) => sum + item.quantity, 0),
    totalPrice: (state) => state.cartList.reduce((sum, item) => sum + item.price * item.quantity, 0)
  },

  actions: {
    initApp() {
      try {
        const token = uni.getStorageSync('token')
        const userInfo = uni.getStorageSync('userInfo')
        const isElderlyMode = uni.getStorageSync('isElderlyMode')

        if (token) this.token = token
        if (userInfo) this.userInfo = userInfo
        if (isElderlyMode !== '') this.isElderlyMode = isElderlyMode
      } catch (e) {
        console.log('initApp error:', e)
      }
    },

    setToken(token) {
      this.token = token
      try {
        uni.setStorageSync('token', token)
      } catch (e) {
        console.log('setToken error:', e)
      }
    },

    setUserInfo(userInfo) {
      this.userInfo = userInfo
      try {
        uni.setStorageSync('userInfo', userInfo)
      } catch (e) {
        console.log('setUserInfo error:', e)
      }
    },

    setElderlyMode(enabled) {
      this.isElderlyMode = enabled
      try {
        uni.setStorageSync('isElderlyMode', enabled)
      } catch (e) {
        console.log('setElderlyMode error:', e)
      }
    },

    setVoiceEnabled(enabled) {
      this.voiceEnabled = enabled
      try {
        uni.setStorageSync('voiceEnabled', enabled)
      } catch (e) {
        console.log('setVoiceEnabled error:', e)
      }
    },

    addToCart(product) {
      const existing = this.cartList.find(item => item.id === product.id)
      if (existing) {
        existing.quantity += product.quantity || 1
      } else {
        this.cartList.push({ ...product, quantity: product.quantity || 1 })
      }
      try {
        uni.setStorageSync('cartList', this.cartList)
      } catch (e) {
        console.log('addToCart error:', e)
      }
    },

    removeFromCart(productId) {
      const index = this.cartList.findIndex(item => item.id === productId)
      if (index > -1) {
        this.cartList.splice(index, 1)
        try {
          uni.setStorageSync('cartList', this.cartList)
        } catch (e) {
          console.log('removeFromCart error:', e)
        }
      }
    },

    updateCartQuantity(productId, quantity) {
      const item = this.cartList.find(item => item.id === productId)
      if (item) {
        item.quantity = quantity
        try {
          uni.setStorageSync('cartList', this.cartList)
        } catch (e) {
          console.log('updateCartQuantity error:', e)
        }
      }
    },

    clearCart() {
      this.cartList = []
      try {
        uni.removeStorageSync('cartList')
      } catch (e) {
        console.log('clearCart error:', e)
      }
    },

    setHealthData(data) {
      this.healthData = data
    },

    setAddressList(addresses) {
      this.addressList = addresses
    },

    addAddress(address) {
      this.addressList.push(address)
      try {
        uni.setStorageSync('addressList', this.addressList)
      } catch (e) {
        console.log('addAddress error:', e)
      }
    },

    updateAddress(address) {
      const index = this.addressList.findIndex(a => a.id === address.id)
      if (index > -1) {
        this.addressList[index] = address
        try {
          uni.setStorageSync('addressList', this.addressList)
        } catch (e) {
          console.log('updateAddress error:', e)
        }
      }
    },

    removeAddress(addressId) {
      const index = this.addressList.findIndex(a => a.id === addressId)
      if (index > -1) {
        this.addressList.splice(index, 1)
        try {
          uni.setStorageSync('addressList', this.addressList)
        } catch (e) {
          console.log('removeAddress error:', e)
        }
      }
    },

    logout() {
      this.token = null
      this.userInfo = null
      this.cartList = []
      this.healthData = null
      try {
        uni.removeStorageSync('token')
        uni.removeStorageSync('userInfo')
        uni.removeStorageSync('cartList')
      } catch (e) {
        console.log('logout error:', e)
      }
    }
  }
})

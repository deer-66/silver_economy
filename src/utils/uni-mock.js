export const uni = {
  navigateTo({ url }) {
    console.log('navigateTo:', url)
  },
  switchTab({ url }) {
    console.log('switchTab:', url)
  },
  navigateBack() {
    history.back()
  },
  showToast({ title, icon = 'none' }) {
    const existing = document.getElementById('uni-toast')
    if (existing) existing.remove()

    const toast = document.createElement('div')
    toast.id = 'uni-toast'
    toast.style.cssText = 'position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);background:rgba(0,0,0,0.75);color:#fff;padding:12px 24px;border-radius:8px;font-size:14px;z-index:9999;text-align:center;'
    toast.textContent = title
    document.body.appendChild(toast)
    setTimeout(() => toast.remove(), 2000)
  },
  showModal({ title, content, success }) {
    if (confirm(`${title}\n\n${content}`)) {
      success && success({ confirm: true })
    } else {
      success && success({ confirm: false })
    }
  },
  showLoading({ title }) {
    const existing = document.getElementById('uni-loading')
    if (existing) existing.remove()

    const loading = document.createElement('div')
    loading.id = 'uni-loading'
    loading.style.cssText = 'position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);background:rgba(0,0,0,0.75);color:#fff;padding:16px 32px;border-radius:8px;font-size:14px;z-index:9999;'
    loading.textContent = title
    document.body.appendChild(loading)
  },
  hideLoading() {
    const loading = document.getElementById('uni-loading')
    if (loading) loading.remove()
  },
  pageScrollTo({ scrollTop, duration = 300 }) {
    window.scrollTo({ top: scrollTop, behavior: 'smooth' })
  },
  getStorageSync(key) {
    try {
      return JSON.parse(localStorage.getItem(key))
    } catch {
      return null
    }
  },
  setStorageSync(key, value) {
    localStorage.setItem(key, JSON.stringify(value))
  },
  removeStorageSync(key) {
    localStorage.removeItem(key)
  }
}

if (typeof window !== 'undefined') {
  window.uni = uni
}

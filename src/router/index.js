import { createRouter, createWebHashHistory } from 'vue-router'
import Home from '../views/Home.vue'
import Login from '../views/Login.vue'
import Category from '../views/Category.vue'
import Cart from '../views/Cart.vue'
import Profile from '../views/Profile.vue'
import OrderList from '../views/OrderList.vue'
import AddressList from '../views/AddressList.vue'
import ChildBind from '../views/ChildBind.vue'
import HealthData from '../views/HealthData.vue'
import AfterSales from '../views/AfterSales.vue'
import CustomerService from '../views/CustomerService.vue'
import Settings from '../views/Settings.vue'
import Search from '../views/Search.vue'

const routes = [
  { path: '/', name: 'Home', component: Home },
  { path: '/login', name: 'Login', component: Login },
  { path: '/category', name: 'Category', component: Category },
  { path: '/cart', name: 'Cart', component: Cart },
  { path: '/profile', name: 'Profile', component: Profile },
  { path: '/orders', name: 'OrderList', component: OrderList },
  { path: '/address', name: 'AddressList', component: AddressList },
  { path: '/childbind', name: 'ChildBind', component: ChildBind },
  { path: '/health', name: 'HealthData', component: HealthData },
  { path: '/aftersales', name: 'AfterSales', component: AfterSales },
  { path: '/service', name: 'CustomerService', component: CustomerService },
  { path: '/settings', name: 'Settings', component: Settings },
  { path: '/search', name: 'Search', component: Search }
]

const router = createRouter({
  history: createWebHashHistory(),
  routes
})

export default router

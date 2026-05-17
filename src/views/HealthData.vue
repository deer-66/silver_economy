<template>
  <div class="page-container health-container">
    <div class="header">
      <span class="back-btn" @click="goBack">‹</span>
      <span class="title">健康数据</span>
      <span class="placeholder"></span>
    </div>

    <div class="content">
      <div class="summary-card">
        <div class="summary-item">
          <span class="summary-value">{{ health.steps }}</span>
          <span class="summary-label">今日步数</span>
          <span class="summary-trend up">+12%</span>
        </div>
        <div class="summary-item">
          <span class="summary-value">{{ health.heartRate }}</span>
          <span class="summary-label">心率(次/分)</span>
          <span class="summary-trend normal">正常</span>
        </div>
        <div class="summary-item">
          <span class="summary-value">{{ health.bloodPressure }}</span>
          <span class="summary-label">血压(mmHg)</span>
          <span class="summary-trend normal">正常</span>
        </div>
        <div class="summary-item">
          <span class="summary-value">{{ health.sleepHours }}</span>
          <span class="summary-label">睡眠(小时)</span>
          <span class="summary-trend up">良好</span>
        </div>
      </div>

      <div class="chart-card">
        <div class="chart-title">近7天步数趋势</div>
        <div class="chart-container">
          <div class="chart-bar-wrapper" v-for="(item, index) in weekSteps" :key="index">
            <div class="chart-bar" :style="{ height: (item / maxSteps * 100) + '%' }"></div>
            <span class="chart-day">{{ item.day }}</span>
          </div>
        </div>
      </div>

      <div class="record-card">
        <div class="card-title">健康记录</div>
        <div class="record-list">
          <div class="record-item" v-for="record in records" :key="record.id">
            <div class="record-icon" :style="{ background: record.color }">{{ record.icon }}</div>
            <div class="record-info">
              <span class="record-name">{{ record.name }}</span>
              <span class="record-time">{{ record.time }}</span>
            </div>
            <span class="record-value">{{ record.value }}</span>
          </div>
        </div>
      </div>

      <div class="device-card">
        <div class="card-title">已连接设备</div>
        <div class="device-list">
          <div class="device-item" v-for="device in devices" :key="device.id">
            <div class="device-icon" :style="{ background: device.color }">
              <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <rect x="7" y="2" width="10" height="20" rx="3" fill="white"/>
                <rect x="10" y="6" width="4" height="8" rx="1" fill="currentColor"/>
              </svg>
            </div>
            <span class="device-name">{{ device.name }}</span>
            <span class="device-status">已连接</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const health = ref({
  steps: 6850,
  heartRate: 72,
  bloodPressure: '128/85',
  sleepHours: 7.5
})

const weekSteps = ref([
  { day: '周一', value: 5200 },
  { day: '周二', value: 6800 },
  { day: '周三', value: 4500 },
  { day: '周四', value: 7200 },
  { day: '周五', value: 8100 },
  { day: '周六', value: 6200 },
  { day: '周日', value: 6850 }
])

const maxSteps = Math.max(...weekSteps.value.map(s => s.value))

const records = ref([
  { id: 1, icon: '❤️', name: '心率测量', time: '今天 08:30', value: '72次/分', color: '#FFE0E0' },
  { id: 2, name: '血压测量', time: '今天 08:32', value: '128/85 mmHg', icon: '', color: '#E0F0FF' },
  { id: 3, name: '血氧测量', time: '昨天 20:15', value: '98%', icon: '💨', color: '#E0FFE0' },
  { id: 4, name: '睡眠分析', time: '昨天', value: '7.5小时', icon: '😴', color: '#F0E0FF' }
])

const devices = ref([
  { id: 1, name: '智能手环', color: '#E64D00' },
  { id: 2, name: '智能血压计', color: '#4A90D9' }
])

const goBack = () => {
  router.back()
}
</script>

<style lang="scss" scoped>
.health-container {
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

.summary-card {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
  margin-bottom: 16px;
}

.summary-item {
  background: #FFFFFF;
  border-radius: 8px;
  padding: 14px;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.summary-value {
  font-size: 28px;
  font-weight: bold;
  color: #E64D00;
  margin-bottom: 4px;
}

.summary-label {
  font-size: 13px;
  color: #999999;
  margin-bottom: 4px;
}

.summary-trend {
  font-size: 12px;
  padding: 2px 8px;
  border-radius: 10px;

  &.up {
    background: #E8F5E9;
    color: #4CAF50;
  }

  &.normal {
    background: #E3F2FD;
    color: #2196F3;
  }
}

.chart-card {
  background: #FFFFFF;
  border-radius: 8px;
  padding: 14px;
  margin-bottom: 16px;
}

.chart-title {
  font-size: 16px;
  font-weight: bold;
  color: #333333;
  margin-bottom: 12px;
}

.chart-container {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  height: 120px;
  padding: 0 4px;
}

.chart-bar-wrapper {
  display: flex;
  flex-direction: column;
  align-items: center;
  flex: 1;
}

.chart-bar {
  width: 20px;
  background: linear-gradient(180deg, #E64D00, #FF6B2C);
  border-radius: 4px;
  min-height: 8px;
  transition: height 0.3s;
}

.chart-day {
  font-size: 11px;
  color: #999999;
  margin-top: 6px;
}

.record-card,
.device-card {
  background: #FFFFFF;
  border-radius: 8px;
  padding: 14px;
  margin-bottom: 16px;
}

.card-title {
  font-size: 16px;
  font-weight: bold;
  color: #333333;
  margin-bottom: 12px;
}

.record-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.record-item {
  display: flex;
  align-items: center;
  padding-bottom: 10px;
  border-bottom: 1px solid #F5F5F5;

  &:last-child {
    border-bottom: none;
    padding-bottom: 0;
  }
}

.record-icon {
  width: 36px;
  height: 36px;
  border-radius: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  margin-right: 10px;
}

.record-info {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.record-name {
  font-size: 15px;
  color: #333333;
}

.record-time {
  font-size: 12px;
  color: #999999;
  margin-top: 2px;
}

.record-value {
  font-size: 14px;
  font-weight: bold;
  color: #E64D00;
}

.device-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.device-item {
  display: flex;
  align-items: center;
}

.device-icon {
  width: 36px;
  height: 36px;
  border-radius: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 10px;

  svg {
    width: 18px;
    height: 18px;
    color: #FFFFFF;
  }
}

.device-name {
  flex: 1;
  font-size: 15px;
  color: #333333;
}

.device-status {
  font-size: 13px;
  color: #4CD964;
}
</style>

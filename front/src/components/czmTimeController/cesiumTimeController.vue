<template>
  <div class="cesium-time-controller">
    <div class="player-controls">
      <!-- 播放/暂停按钮 -->
      <button @click="togglePlay" class="play-pause-btn">
        {{ isPlaying ? '❚❚' : '▶' }}
      </button>

      <!-- 进度条 -->
      <div class="time-range-labels">
<!--        <span class="start-time">{{ formatTime(startTime.value) }}</span>-->
<!--        <span class="start-time">{{ startTime.value }}</span>-->
        <input
            type="range"
            class="time-slider"
            v-model="progress"
            @input="onSliderInput"
            @change="onSliderChange"
            min="0"
            max="100"
            step="0.1"
        />
<!--        <span class="end-time">{{  formatTime(stopTime.value) }}</span>-->
<!--        <span class="end-time">{{ stopTime.value }}</span>-->
      </div>

      <!-- 时间显示 -->
      <span class="time-display">
        当前时间：{{ formatTime(currentTime) }}
        <br/>
        时间段：{{ formatTime(startTime) }} 至 {{ formatTime(stopTime) }}
<!--        时间段：{{ startTime }} 至 {{ stopTime }}-->
      </span>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, onBeforeUnmount, watchEffect } from 'vue';
import * as Cesium from 'cesium';

const props = defineProps({
  viewer: {
    type: Object,
    required: true
  }
});

// ========== 响应式状态 ==========
const progress = ref(0);
const isPlaying = ref(false);
const currentTime = ref(new Date());
const startTime = ref(null);   // 用于 formatTime
const stopTime = ref(null);    // 用于 formatTime

// ========== 本地变量 ==========
let clock = null;

// ========== 工具函数 ==========

// 转utc时间格式
// const formatTime = (julianOrDate) => {
//   console.log('格式化时间:', julianOrDate);
//   if (!julianOrDate) return 'N/A';
//
//   const date = julianOrDate instanceof Cesium.JulianDate
//       ? Cesium.JulianDate.toDate(julianOrDate)
//       : julianOrDate;
//
//   // 格式化日期和时间
//   const year = date.getUTCFullYear();
//   const month = String(date.getUTCMonth() + 1).padStart(2, '0');
//   const day = String(date.getUTCDate()).padStart(2, '0');
//   const hour = String(date.getUTCHours()).padStart(2, '0');
//   const minute = String(date.getUTCMinutes()).padStart(2, '0');
//   const second = String(date.getUTCSeconds()).padStart(2, '0');
//
//   return `${year}-${month}-${day} ${hour}:${minute}:${second}`;
// };

//转北京时间
const formatTime = (julianOrDate) => {

  if (!julianOrDate) {
    console.log('格式化时间:', julianOrDate);
    return 'N/A';
  }


  const date = julianOrDate instanceof Cesium.JulianDate
      ? Cesium.JulianDate.toDate(julianOrDate)
      : julianOrDate;

  //  使用 getFullYear(), getMonth(), getHours() 等本地方法
  const year = date.getFullYear();
  const month = String(date.getMonth() + 1).padStart(2, '0');
  const day = String(date.getDate()).padStart(2, '0');
  const hour = String(date.getHours()).padStart(2, '0');      // 本地小时
  const minute = String(date.getMinutes()).padStart(2, '0');
  const second = String(date.getSeconds()).padStart(2, '0');

  return `${year}-${month}-${day} ${hour}:${minute}:${second}`;
};

// ========== 同步函数 ==========
const syncTimeRange = () => {
  // console.log('🎯 syncTimeRange 被调用');
  if (clock) {
    // console.log('✅ clock 存在', clock);
    // console.log('⏰ clock.startTime:', clock.startTime);
    // console.log('⏹️ clock.stopTime:', clock.stopTime);

    startTime.value = clock.startTime;
    stopTime.value = clock.stopTime;

    // 🔥 加上这两行调试
    // console.log('🕒 startTime.value 赋值为:', startTime.value);
    // console.log('🕒 stopTime.value 赋值为:', stopTime.value);


    syncProgress(); // 范围变了，进度也要重算
  }
  else {
    //console.log('❌ clock 为 null');
  }
};

const syncCurrentTime = () => {
  if (clock) {
    currentTime.value = Cesium.JulianDate.toDate(clock.currentTime);
    syncProgress();
  }
};

const syncProgress = () => {
  if (!clock || !startTime.value || !stopTime.value) return;

  const total = Cesium.JulianDate.secondsDifference(stopTime.value, startTime.value);
  const elapsed = Cesium.JulianDate.secondsDifference(clock.currentTime, startTime.value);
  progress.value = Math.max(0, Math.min(100, parseFloat(((elapsed / total) * 100).toFixed(1))));
};

// ========== 核心逻辑 ==========
// 1. 监听 viewer 变化，获取 clock
watch(
    () => props.viewer,
    (newViewer) => {
      //console.log('👀 viewer 变化:', newViewer);
      if (newViewer && newViewer.clock) {
        clock = newViewer.clock;


        //console.log('🔄 syncTimeRange() 即将执行');
        // 立即同步一次
        syncTimeRange();
        //console.log('🔄 syncTimeRange() 执行完毕');
        syncCurrentTime();
        isPlaying.value = clock.shouldAnimate;
      }
    },
    { immediate: true }
);

// 2. ✅ 关键：持续监听 clock 的 startTime/stopTime 变化
watchEffect(() => {

  //console.log('时间范围变化:', startTime.value, stopTime.value);
  if (clock) {
    //console.log('clock', clock);
    // 同步时间范围
    startTime.value = clock.startTime;
    stopTime.value = clock.stopTime;
    //console.log('赋值后的开始结束时间', startTime.value, stopTime.value);
    // 重新计算进度
    syncProgress();
  }
});

// 3. 监听时钟 tick（实时更新当前时间）
const onTick = (currentClock) => {
  syncCurrentTime();
  isPlaying.value = currentClock.shouldAnimate;
};

if (clock?.onTick) {
  clock.onTick.addEventListener(onTick);
}

onBeforeUnmount(() => {
  if (clock?.onTick) {
    clock.onTick.removeEventListener(onTick);
  }
});

// ========== 用户交互 ==========
const togglePlay = () => {
  if (clock) {
    clock.shouldAnimate = !clock.shouldAnimate;
  }
};

const onSliderInput = () => {
  if (clock) {
    clock.shouldAnimate = false; // 拖动时暂停
    applyProgressToTime();
  }
};

const onSliderChange = () => {
  //console.log('时间跳转完成:', progress.value + '%');
  //console.log(`开始时间${startTime.value }结束时间${stopTime.value}`);
};

const applyProgressToTime = () => {
  if (!clock || !startTime.value || !stopTime.value) return;

  const p = progress.value / 100;
  const totalSeconds = Cesium.JulianDate.secondsDifference(stopTime.value, startTime.value);
  const offsetSeconds = totalSeconds * p;
  const targetTime = Cesium.JulianDate.addSeconds(
      startTime.value,
      offsetSeconds,
      new Cesium.JulianDate()
  );
  clock.currentTime = targetTime;
  currentTime.value = Cesium.JulianDate.toDate(targetTime);
};
</script>

<style scoped>
/* 样式保持不变 */
.cesium-time-controller {
  position: absolute;
  bottom: 20px;
  left: 50%;
  transform: translateX(-50%);
  width: 80%; /* 调整宽度以适应进度条 */
  background: rgba(0, 0, 0, 0.7);
  padding: 10px;
  border-radius: 8px;
  color: white;
  font-family: Arial, sans-serif;
  z-index: 1000;
}

.player-controls {
  display: flex;
  align-items: center;
  gap: 10px;
  width: 100%; /* 确保子元素占满整个宽度 */
}

.play-pause-btn {
  background: #1e90ff;
  color: white;
  border: none;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  font-size: 16px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.play-pause-btn:hover {
  background: #0066cc;
}

.time-range-labels {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex: 1; /* 让进度条区域占据剩余空间 */
}

.time-range-labels .start-time,
.time-range-labels .end-time {
  font-size: 0.9em;
  color: #666;
}

.time-slider {
  width: 100%; /* 确保进度条占满其父容器的宽度 */
  margin: 0 10px;
}

.time-slider {
  flex: 1;
  height: 6px;
  border-radius: 3px;
  background: #333;
  outline: none;
  -webkit-appearance: none;
}

.time-slider::-webkit-slider-thumb {
  appearance: none;
  width: 14px;
  height: 14px;
  border-radius: 50%;
  background: #1e90ff;
  cursor: pointer;
}

.time-slider::-moz-range-thumb {
  width: 14px;
  height: 14px;
  border-radius: 50%;
  background: #1e90ff;
  cursor: pointer;
  border: none;
}

.time-display {
  font-size: 14px;
  font-family: monospace;
  min-width: 100px;
  text-align: right;
}
</style>

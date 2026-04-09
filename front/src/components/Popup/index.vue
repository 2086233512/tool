<template>
  <div class="map-popup-container" ref="containerRef" v-if="visible">
    <!-- <svg v-show="showAnchorLine" class="line-wrap">
      <line ref="lineRef" stroke="#9fe511" stroke-width="2" stroke-dasharray="10,10"></line>
    </svg> -->
    <svg v-show="showAnchorLine" class="line-wrap">
<!--      <polygon ref="lineRef" style="fill: #efefef; stroke-width: 2; stroke: rgba(0, 0, 0, 0.15)"></polygon>-->
      <line ref="lineRef" stroke="#9fe511" stroke-width="2" stroke-dasharray="10,10"></line>
    </svg>
    <div class="map-popup-wrapper" ref="popupRef" :style="{ top: popupTop + 'px', left: popupLeft + 'px' }">
      <div class="header-wrapper no-select" @mousedown="handleMouseDown">
        <slot name="header">
          <span>自定义弹框</span>
        </slot>
        <el-icon class="close-icon" @click="handleClose">
          <Close />
        </el-icon>
      </div>

      <div class="content-wrapper">
        <slot>自定义内容</slot>
      </div>
      <div class="footer-wrapper no-select">
        <slot name="footer"></slot>
      </div>
    </div>
    <div ref="startPointRef" class="start-point"></div>
  </div>
</template>


<script setup>

import { ref, onMounted, onBeforeUnmount, nextTick } from 'vue';
import * as Cesium from 'cesium';
// import useMapStore from '@/store/modules/map';

// const mapStore = useMapStore();
const emits = defineEmits(['close']);
const visible = defineModel({ default: true });

const props = defineProps({
  position: {
    type: Cesium.Cartesian3,
    required: true
  },
  offset: {
    type: Object,
    default: () => ({ x: 0, y: -10 })
  },
  showCloseButton: {
    type: Boolean,
    default: true
  },
  initX: {
    type: Number,
    default: 100
  },
  initY: {
    type: Number,
    default: -300
  },
  showAnchorLine: {
    type: Boolean,
    default: true
  },
  anchorWidth: {
    type: Number,
    default: 30
  },
  viewer:{
    type: Object,
    required: true
  }
});

// const popupTop = ref(props.initY);
// const popupLeft = ref(props.initX);
const popupTop = ref(props.initY + props.offset.y);
const popupLeft = ref(props.initX + props.offset.x);
const containerRef = ref();
const popupRef = ref();
const lineRef = ref();
const startPointRef = ref();

const handleClose = () => {
  visible.value = false;
  emits('close');
};

let isMove = false;
const handleMouseDown = (e) => {
  const target = popupRef.value;
  let startX = e.clientX - parseInt(window.getComputedStyle(target).left);
  let startY = e.clientY - parseInt(window.getComputedStyle(target).top);

  const _mouseMove = (moveEvent) => {
    isMove = true;
    let newX = moveEvent.clientX - startX;
    let newY = moveEvent.clientY - startY;
    popupTop.value = newY;
    popupLeft.value = newX;
    updateLine();
  };

  const _mouseUp = () => {
    isMove = false;
    document.removeEventListener('mousemove', _mouseMove);
    document.removeEventListener('mouseup', _mouseUp);
  };
  document.addEventListener('mousemove', _mouseMove);
  document.addEventListener('mouseup', _mouseUp);
};

const updateLine = () => {
  const startPoint = getElementPosition(startPointRef.value, containerRef.value);
  const endPoint = getElementPosition(popupRef.value, containerRef.value);

  const start = { x: startPoint.left, y: startPoint.top };
  const end = { x: endPoint.left + endPoint.width / 2, y: endPoint.top + endPoint.height / 2 };

  // let points = '';
  // if ((end.x > start.x && end.y < start.y) || (end.x < start.x && end.y > start.y)) {
  //   points = `${start.x + props.offset.x},${start.y + props.offset.y} ${end.x - props.anchorWidth},${end.y} ${end.x},${end.y} ${end.x},${end.y + props.anchorWidth} ${start.x + props.offset.x},${start.y + props.offset.y}`;
  // } else {
  //   points = `${start.x + props.offset.x},${start.y + props.offset.y} ${end.x},${end.y - props.anchorWidth} ${end.x},${end.y} ${end.x - props.anchorWidth},${end.y} ${start.x + props.offset.x},${start.y + props.offset.y}`;
  // }
  // setAttributes(lineRef.value, { points });

  const attributes = {
    x1: start.x,
    y1: start.y,
    x2: end.x,
    y2: end.y
  };
  setAttributes(lineRef.value, attributes);


};

const getElementPosition = (element, parent) => {
  let offsetLeft = 0;
  let offsetTop = 0;
  let offsetWidth = 0;
  let offsetHeight = 0;

  if (parent) {
    while (element && element !== parent) {
      offsetLeft += element.offsetLeft;
      offsetTop += element.offsetTop;
      offsetWidth += element.offsetWidth;
      offsetHeight += element.offsetHeight;
      element = element.offsetParent;
    }
  } else {
    offsetLeft += element.offsetLeft;
    offsetTop += element.offsetTop;
    offsetWidth += element.offsetWidth;
    offsetHeight += element.offsetHeight;
  }

  return { left: offsetLeft, top: offsetTop, width: offsetWidth, height: offsetHeight };
};

let listen = null;

onMounted(() => {
  // const viewer = mapStore.getMap();
  const viewer = props.viewer;
  const position = props.position;

  nextTick(() => {
    listen = viewer.scene.postRender.addEventListener(() => {
      if (Cesium.defined(position) && containerRef.value) {
        updateLine();
        const windowPosition = viewer.scene.cartesianToCanvasCoordinates(position);
        containerRef.value.style.left = windowPosition.x + 'px';
        containerRef.value.style.top = windowPosition.y  + 'px';
      }
    });
  });
});

const setAttributes = (element, attributes) => {
  if (!element) return;
  Object.entries(attributes).forEach(([key, value]) => {
    element.setAttribute(key, value.toString());
  });
};

onBeforeUnmount(() => {
  if (listen) {
    listen();
    listen = null;
  }
});
</script>

<style scoped lang="scss">
.map-popup-container {
  user-select: none;
  position: relative;
  height: 0;
  z-index: 2000;
  .start-point {
    position: absolute;
  }
}
//.map-popup-container {
//  position: absolute !important;  /* 让锚线起点跟随地图点位 */
//  height: 0 !important;
//  width: 0 !important;
//  pointer-events: none;
//}
//.line-wrap {
//  position: absolute;
//  left: 0;
//  top: 0;
//  width: 9999px;
//  height: 9999px;
//  overflow: visible;
//  pointer-events: none;
//  z-index: 2000;
//}

.map-popup-wrapper {
  z-index: 2000;
  position: absolute;
  border-radius: 5px;
  width: 340px;
  box-shadow:
      rgba(0, 0, 0, 0.12) 0px 1px 3px,
      rgba(0, 0, 0, 0.24) 0px 1px 2px;
}

.header-wrapper {
  z-index: 2;
  position: relative;
  display: flex;
  justify-content: space-between;
  padding: 0 5px;
  align-items: center;
  width: 100%;
  height: 32px;
  background-color: #efefef;
  font-size: 15px;
  background-color:  rgba(41, 55, 73, 0.8);
  font-family: 微软雅黑;
  cursor: move;
  box-shadow:
      rgba(0, 0, 0, 0.12) 0px 1px 3px,
      rgba(0, 0, 0, 0.24) 0px 1px 2px;
}

 .content-wrapper {
   background:  rgba(41, 55, 73, 0.8);
   border-bottom: 5px;
 }

.footer-wrapper {
  padding: 0 5px;
  align-items: center;
  width: 100%;
  // background-color: rgba($color: #ffffff, $alpha: 0.3);
  font-size: 15px;
  font-family: 微软雅黑;
}

.close-icon {
  position: absolute;
  right: 5px;
  cursor: pointer;
  font-size: 20px;
  // transform: scale(0.9);
  transition: transform 200ms ease;
  color: white;

  &:hover {
    transform: scale(1.2);
    background-color:  rgba(41, 55, 73, 0.8);
  }
}

.line-wrap {
  user-select: none;
  pointer-events: none;
  position: absolute;
  left: 0;
  top: 0;
  width: 1px;
  height: 1px;
  overflow: visible;
  z-index: 2000;

  // box-shadow:
  //   rgba(0, 0, 0, 0.12) 0px 1px 3px,
  //   rgba(0, 0, 0, 0.24) 0px 1px 2px;
}


</style>

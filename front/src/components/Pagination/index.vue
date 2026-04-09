<template>
  <div :class="{ 'hidden': hidden }" class="pagination-container">
    <el-pagination
      :background="background"
      v-model:current-page="currentPage"
      v-model:page-size="pageSize"
      :layout="layout"
      :page-sizes="pageSizes"
      :pager-count="pagerCount"
      :total="total"
      @size-change="handleSizeChange"
      @current-change="handleCurrentChange"
    />
  </div>
</template>

<script setup>
import { scrollTo } from '@/utils/scroll-to'

const props = defineProps({
  total: {
    required: true,
    type: Number
  },
  page: {
    type: Number,
    default: 1
  },
  limit: {
    type: Number,
    default: 20
  },
  pageSizes: {
    type: Array,
    default() {
      return [10, 20, 30, 50]
    }
  },
  // 移动端页码按钮的数量端默认值5
  pagerCount: {
    type: Number,
    default: document.body.clientWidth < 992 ? 5 : 7
  },
  layout: {
    type: String,
    default: 'total, sizes, prev, pager, next, jumper'
  },
  background: {
    type: Boolean,
    default: true
  },
  autoScroll: {
    type: Boolean,
    default: true
  },
  hidden: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits()
const currentPage = computed({
  get() {
    return props.page
  },
  set(val) {
    emit('update:page', val)
  }
})
const pageSize = computed({
  get() {
    return props.limit
  },
  set(val){
    emit('update:limit', val)
  }
})

function handleSizeChange(val) {
  if (currentPage.value * val > props.total) {
    currentPage.value = 1
  }
  emit('pagination', { page: currentPage.value, limit: val })
  if (props.autoScroll) {
    scrollTo(0, 800)
  }
}

function handleCurrentChange(val) {
  emit('pagination', { page: val, limit: pageSize.value })
  if (props.autoScroll) {
    scrollTo(0, 800)
  }
}
</script>

<style scoped lang="scss">
.pagination-container {
  background: var(--neutral-50);
  padding: 16px;
  border-radius: var(--border-radius-lg);
  box-shadow: var(--shadow-sm);
  transition: all var(--transition-normal);
  margin-top: 24px;
  display: flex;
  justify-content: flex-end;
  align-items: center;
}

.pagination-container:hover {
  box-shadow: var(--shadow-md);
}

.pagination-container.hidden {
  display: none;
}

// 适配暗黑模式
html.dark .pagination-container {
  background: var(--neutral-800);
  box-shadow: none;
  border: 1px solid var(--neutral-700);
}

html.dark .pagination-container:hover {
  box-shadow: var(--shadow-md);
}

// 自定义分页组件样式
:deep(.el-pagination) {
  display: flex;
  align-items: center;
  gap: 8px;
  
  .el-pagination__sizes {
    margin-right: 16px;
    
    .el-select .el-input {
      width: 120px;
      
      .el-input__wrapper {
        border-radius: var(--border-radius-md);
        transition: all var(--transition-fast);
        
        &:hover {
          box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
        }
        
        &.is-focus {
          box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.2);
        }
      }
    }
  }
  
  .el-pagination__total {
    color: var(--neutral-600);
    font-size: 14px;
  }
  
  .el-pager {
    display: flex;
    gap: 4px;
    
    li {
      border-radius: var(--border-radius-md);
      transition: all var(--transition-fast);
      margin: 0;
      
      &:hover {
        color: var(--primary);
        transform: translateY(-1px);
      }
      
      &.active {
        background-color: var(--primary);
        color: white;
        
        &:hover {
          background-color: var(--primary-dark);
          color: white;
        }
      }
    }
  }
  
  .el-pagination__prev,
  .el-pagination__next {
    border-radius: var(--border-radius-md);
    transition: all var(--transition-fast);
    
    &:hover:not(.is-disabled) {
      color: var(--primary);
      transform: translateY(-1px);
    }
  }
  
  .el-pagination__jump {
    display: flex;
    align-items: center;
    gap: 8px;
    
    input {
      border-radius: var(--border-radius-md);
      transition: all var(--transition-fast);
      
      &:hover {
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
      }
      
      &:focus {
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.2);
      }
    }
  }
}

// 适配暗黑模式
html.dark :deep(.el-pagination) {
  .el-pagination__total {
    color: var(--neutral-400);
  }
  
  .el-pager {
    li {
      &:hover {
        color: var(--primary-light);
      }
    }
  }
  
  .el-pagination__prev,
  .el-pagination__next {
    &:hover:not(.is-disabled) {
      color: var(--primary-light);
    }
  }
}
</style>
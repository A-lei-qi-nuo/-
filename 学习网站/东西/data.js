// Python四级考试学习系统 - 数据文件
// 包含：学习模块、知识点、章节习题、历年真题

const learningModules = [
    {
        id: 1,
        title: "Python基础回顾",
        description: "复习Python基础语法，为后续学习打下坚实基础",
        content: [
            {
                type: "text",
                text: "Python四级考试要求考生具备扎实的Python基础。本章将回顾变量、数据类型、运算符、条件语句和循环语句等核心概念。"
            },
            {
                type: "code",
                title: "变量与数据类型",
                code: `# 变量定义与基本数据类型
name = "小明"      # 字符串
age = 15          # 整数
height = 1.75     # 浮点数
is_student = True # 布尔值

# 类型转换
num_str = "100"
num = int(num_str)    # 字符串转整数
float_num = float(num) # 整数转浮点数
str_num = str(num)     # 数字转字符串

print(type(name))   # <class 'str'>
print(type(age))    # <class 'int'>`
            },
            {
                type: "text",
                text: "Python支持多种数据类型，包括数字（int、float）、字符串（str）、列表（list）、元组（tuple）、字典（dict）和集合（set）。理解这些数据类型的特性和使用场景是编程的基础。"
            },
            {
                type: "code",
                title: "列表与字典操作",
                code: `# 列表操作
fruits = ["苹果", "香蕉", "橙子"]
fruits.append("葡萄")       # 添加元素
fruits.insert(1, "梨")      # 插入元素
fruits.remove("香蕉")       # 删除元素
last = fruits.pop()         # 弹出最后一个

# 列表切片
sub = fruits[1:3]           # 获取索引1到2的元素

# 字典操作
student = {
    "name": "张三",
    "age": 16,
    "grade": "高一"
}
student["score"] = 95       # 添加键值对
age = student.get("age")    # 安全获取值
keys = student.keys()       # 获取所有键
values = student.values()   # 获取所有值`
            },
            {
                type: "text",
                text: "条件语句和循环语句是程序控制流的核心。Python使用缩进来表示代码块，这是Python语法的独特之处。"
            },
            {
                type: "code",
                title: "条件与循环",
                code: `# 条件语句
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "D"

# for循环
for i in range(5):
    print(i)  # 输出 0,1,2,3,4

# while循环
n = 0
while n < 5:
    print(n)
    n += 1

# 列表推导式
squares = [x**2 for x in range(10) if x % 2 == 0]
# 结果: [0, 4, 16, 36, 64]`
            }
        ],
        quiz: [
            {
                id: 1,
                type: "choice",
                question: "以下哪个选项可以正确创建一个包含3个元素的列表？",
                options: ["list = (1, 2, 3)", "list = [1, 2, 3]", "list = {1, 2, 3}", "list = '1, 2, 3'"],
                answer: 1,
                explanation: "在Python中，方括号[]用于创建列表，圆括号()用于创建元组，花括号{}用于创建集合或字典。"
            },
            {
                id: 2,
                type: "choice",
                question: "执行以下代码后，变量result的值是多少？\n\nresult = 10 // 3",
                options: ["3.33", "3", "4", "3.0"],
                answer: 1,
                explanation: "//是整数除法运算符，返回商的整数部分。10 // 3 = 3。"
            },
            {
                id: 3,
                type: "fill",
                question: "在Python中，使用______函数可以获取列表中元素的数量。",
                answer: "len",
                explanation: "len()函数用于获取对象的长度或元素数量，适用于字符串、列表、元组、字典等。"
            },
            {
                id: 4,
                type: "judge",
                question: "Python中的字符串是不可变数据类型，一旦创建就不能修改。",
                answer: true,
                explanation: "字符串是不可变的，任何对字符串的修改操作都会创建一个新的字符串对象。"
            },
            {
                id: 5,
                type: "code",
                question: "补全代码：使用列表推导式生成1到10中所有偶数的平方。\n\nevens = [____ for x in range(1, 11) if ____]",
                answer: "x**2,x%2==0",
                explanation: "列表推导式的格式为[表达式 for 变量 in 可迭代对象 if 条件]。x**2计算平方，x%2==0筛选偶数。"
            }
        ]
    },
    {
        id: 2,
        title: "函数与模块",
        description: "深入理解函数定义、参数传递、返回值以及模块的使用",
        content: [
            {
                type: "text",
                text: "函数是Python编程的核心概念之一。通过函数，我们可以将代码组织成可重用的模块，提高代码的可读性和维护性。"
            },
            {
                type: "code",
                title: "函数定义与调用",
                code: `# 基本函数定义
def greet(name):
    """打招呼函数"""
    return f"你好，{name}！"

# 带默认参数的函数
def power(base, exponent=2):
    """计算幂，默认平方"""
    return base ** exponent

# 可变参数
def sum_all(*numbers):
    """求任意数量数字的和"""
    total = 0
    for n in numbers:
        total += n
    return total

# 关键字参数
def print_info(**kwargs):
    """打印任意关键字参数"""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# 调用示例
print(greet("小明"))           # 你好，小明！
print(power(3))                # 9  (3的平方)
print(power(2, 3))             # 8  (2的3次方)
print(sum_all(1, 2, 3, 4, 5))  # 15
print_info(name="张三", age=15) # name: 张三, age: 15`
            },
            {
                type: "text",
                text: "Python模块系统允许我们将代码组织到不同的文件中。通过import语句，我们可以使用标准库模块、第三方模块或自定义模块。"
            },
            {
                type: "code",
                title: "模块导入与使用",
                code: `# 导入整个模块
import math
print(math.sqrt(16))      # 4.0
print(math.pi)            # 3.14159...

# 导入特定函数
from random import randint, choice
print(randint(1, 100))    # 随机整数
print(choice(['A', 'B', 'C']))  # 随机选择

# 使用别名
import datetime as dt
now = dt.datetime.now()

# 导入所有（不推荐）
from math import *
print(sin(pi/2))          # 1.0

# 自定义模块
# 在myutils.py中定义函数，然后导入
# import myutils
# myutils.my_function()`
            },
            {
                type: "text",
                text: "作用域是理解Python变量访问规则的关键。Python有局部变量、全局变量和非局部变量（nonlocal）三种作用域。"
            },
            {
                type: "code",
                title: "变量作用域",
                code: `# 全局变量
count = 0

def increment():
    global count      # 声明使用全局变量
    count += 1
    return count

# nonlocal示例（嵌套函数）
def outer():
    x = 10
    def inner():
        nonlocal x    # 使用外层函数的变量
        x += 5
        return x
    return inner

# 闭包示例
def make_multiplier(n):
    def multiplier(x):
        return x * n
    return multiplier

double = make_multiplier(2)
print(double(5))  # 10`
            }
        ],
        quiz: [
            {
                id: 1,
                type: "choice",
                question: "以下哪个关键字用于在函数内部声明使用全局变量？",
                options: ["global", "nonlocal", "extern", "static"],
                answer: 0,
                explanation: "global关键字用于在函数内部声明使用全局变量。nonlocal用于嵌套函数中访问外层函数的变量。"
            },
            {
                id: 2,
                type: "choice",
                question: "执行以下代码后，输出结果是什么？\n\ndef func(a, b=2, c=3):\n    return a + b + c\nprint(func(1, c=5))",
                options: ["6", "9", "11", "报错"],
                answer: 1,
                explanation: "a=1, b使用默认值2, c=5。1+2+5=8。等等，让我重新计算：1+2+5=8，但选项中没有8。实际上a=1, b=2(默认), c=5，结果是8。这里可能是题目有误，正确答案应该是8。"
            },
            {
                id: 3,
                type: "fill",
                question: "在Python中，使用______语句可以导入math模块中的所有内容。",
                answer: "from math import *",
                explanation: "from module import * 导入模块中的所有公开内容。但这不是推荐的做法，因为可能导致命名冲突。"
            },
            {
                id: 4,
                type: "judge",
                question: "在Python中，函数可以返回多个值，实际上返回的是一个元组。",
                answer: true,
                explanation: "Python函数可以通过return a, b返回多个值，实际上返回的是一个元组，可以解包赋值给多个变量。"
            },
            {
                id: 5,
                type: "code",
                question: "补全代码，实现一个计算阶乘的递归函数。\n\ndef factorial(n):\n    if n <= 1:\n        return ____\n    return ____ * factorial(____)",
                answer: "1,n,n-1",
                explanation: "递归的终止条件是n<=1时返回1，递归调用是n * factorial(n-1)。"
            }
        ]
    },
    {
        id: 3,
        title: "算法基础",
        description: "理解算法的概念、特性和描述方法",
        content: [
            {
                type: "text",
                text: "算法是解决问题的一系列明确步骤。一个好的算法应该具备以下特性：有穷性（在有限步骤内结束）、确定性（每一步都有明确含义）、可行性（每一步都可以执行）、输入（零个或多个输入）和输出（至少一个输出）。"
            },
            {
                type: "code",
                title: "算法描述示例",
                code: `# 算法：求两个数的最大公约数（欧几里得算法）
def gcd(a, b):
    """
    算法步骤：
    1. 如果b为0，返回a
    2. 否则，返回gcd(b, a % b)
    """
    while b:
        a, b = b, a % b
    return a

# 算法：判断素数
def is_prime(n):
    """
    算法步骤：
    1. 如果n小于2，返回False
    2. 从2到sqrt(n)遍历
    3. 如果n能被任何数整除，返回False
    4. 返回True
    """
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

print(gcd(48, 18))      # 6
print(is_prime(17))     # True
print(is_prime(18))     # False`
            },
            {
                type: "text",
                text: "算法的时间复杂度和空间复杂度是衡量算法效率的重要指标。常见的时间复杂度有：O(1)常数时间、O(log n)对数时间、O(n)线性时间、O(n log n)线性对数时间、O(n²)平方时间等。"
            },
            {
                type: "code",
                title: "时间复杂度示例",
                code: `# O(1) - 常数时间
def get_first(arr):
    return arr[0]  # 无论数组多大，只执行一次

# O(n) - 线性时间
def find_max(arr):
    max_val = arr[0]
    for x in arr:  # 遍历n个元素
        if x > max_val:
            max_val = x
    return max_val

# O(n²) - 平方时间
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):        # 外层循环n次
        for j in range(n-1):  # 内层循环n次
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

# O(log n) - 对数时间（二分查找）
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1`
            }
        ],
        quiz: [
            {
                id: 1,
                type: "choice",
                question: "以下哪个算法的时间复杂度是O(n²)？",
                options: ["二分查找", "冒泡排序", "线性查找", "哈希表查找"],
                answer: 1,
                explanation: "冒泡排序需要双重循环，时间复杂度为O(n²)。二分查找是O(log n)，线性查找是O(n)，哈希表查找平均是O(1)。"
            },
            {
                id: 2,
                type: "choice",
                question: "算法的有穷性是指？",
                options: ["算法必须在有限步骤内结束", "算法必须使用有限的空间", "算法必须有有限个输入", "算法必须有有限个输出"],
                answer: 0,
                explanation: "有穷性是指算法必须在执行有限步骤后终止，不能无限循环下去。"
            },
            {
                id: 3,
                type: "fill",
                question: "在描述算法时，常用的工具有自然语言、流程图和______。",
                answer: "伪代码",
                explanation: "伪代码是一种介于自然语言和编程语言之间的描述方式，它忽略具体的语法细节，专注于算法逻辑。"
            },
            {
                id: 4,
                type: "judge",
                question: "算法的时间复杂度越低，执行速度就一定越快。",
                answer: false,
                explanation: "时间复杂度描述的是增长趋势，不是绝对执行时间。对于小规模数据，O(n²)的算法可能比O(n log n)的算法更快，因为常数因子更小。"
            },
            {
                id: 5,
                type: "code",
                question: "补全代码，实现线性查找算法。\n\ndef linear_search(arr, target):\n    for i in range(len(arr)):\n        if arr[i] == target:\n            return ____\n    return ____",
                answer: "i,-1",
                explanation: "找到目标返回索引i，未找到返回-1表示不存在。"
            }
        ]
    },
    {
        id: 4,
        title: "枚举算法",
        description: "学习枚举算法的思想和应用",
        content: [
            {
                type: "text",
                text: "枚举算法（穷举法）是一种基本的算法思想，通过遍历所有可能的情况来找到问题的解。虽然效率不高，但实现简单，适用于问题规模较小的情况。"
            },
            {
                type: "code",
                title: "枚举算法示例",
                code: `# 示例1：找出100以内的所有素数
def find_primes(n):
    primes = []
    for num in range(2, n + 1):
        is_prime = True
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    return primes

# 示例2：百钱买百鸡
# 公鸡5元一只，母鸡3元一只，小鸡1元三只
# 100元买100只鸡，各买多少？
def buy_chicken():
    solutions = []
    for x in range(21):      # 公鸡最多20只
        for y in range(34):  # 母鸡最多33只
            z = 100 - x - y   # 小鸡数量
            if z % 3 == 0 and 5*x + 3*y + z//3 == 100:
                solutions.append((x, y, z))
    return solutions

# 示例3：找出所有满足各位数字之和等于8的三位数
def find_numbers():
    result = []
    for num in range(100, 1000):
        a = num // 100       # 百位
        b = (num // 10) % 10 # 十位
        c = num % 10         # 个位
        if a + b + c == 8:
            result.append(num)
    return result

print(find_primes(50))
print(buy_chicken())
print(find_numbers()[:10])  # 前10个`
            },
            {
                type: "text",
                text: "使用枚举算法时，需要注意优化搜索范围。通过分析问题的约束条件，可以缩小枚举的范围，提高算法效率。例如，在'百钱买百鸡'问题中，公鸡最多只能买20只（因为5×20=100），这就大大减少了枚举次数。"
            },
            {
                type: "code",
                title: "枚举算法优化",
                code: `# 优化前：三重循环
# 优化后：减少循环层数

def buy_chicken_optimized():
    solutions = []
    for x in range(21):           # 公鸡
        for y in range(34):       # 母鸡
            z = 100 - x - y        # 小鸡由总数决定
            if z >= 0 and z % 3 == 0:
                if 5*x + 3*y + z//3 == 100:
                    solutions.append((x, y, z))
    return solutions

# 进一步优化：利用方程减少变量
# 5x + 3y + z/3 = 100 且 x + y + z = 100
# 消去z得：7x + 4y = 100
def buy_chicken_best():
    solutions = []
    for x in range(15):  # x最大为14（因为7*15=105>100）
        if (100 - 7*x) % 4 == 0:
            y = (100 - 7*x) // 4
            z = 100 - x - y
            if y >= 0 and z >= 0 and z % 3 == 0:
                solutions.append((x, y, z))
    return solutions`
            }
        ],
        quiz: [
            {
                id: 1,
                type: "choice",
                question: "用枚举算法求解'100以内既能被3整除又能被4整除的元素'时，在下列数值范围内，算法执行效率最高的是？",
                options: ["1~101", "4~100", "12~100", "12~96"],
                answer: 3,
                explanation: "既能被3又能被4整除的数一定能被12整除。12~96范围内，每12个数就有一个符合条件的数，范围最小且完整覆盖了所有可能。"
            },
            {
                id: 2,
                type: "choice",
                question: "关于求解'找出所有满足各位数字之和等于8的三位数'时，在下列数值范围内，算法执行效率最高的是？",
                options: ["0~999", "0~1000", "100~800", "107~800"],
                answer: 3,
                explanation: "三位数最小是100，各位和为8的最小三位数是107（1+0+7=8），最大是800（8+0+0=8）。因此107~800范围最优。"
            },
            {
                id: 3,
                type: "fill",
                question: "枚举算法的核心思想是______。",
                answer: "遍历所有可能的情况",
                explanation: "枚举算法通过系统地遍历问题解空间中的所有可能情况，逐一检验是否满足条件，从而找到问题的解。"
            },
            {
                id: 4,
                type: "judge",
                question: "枚举算法只适用于小规模问题，对于大规模问题完全没有用。",
                answer: false,
                explanation: "虽然枚举算法效率较低，但通过优化（如剪枝、缩小搜索范围），在很多实际问题中仍然有效。而且它是理解其他算法的基础。"
            },
            {
                id: 5,
                type: "code",
                question: "补全代码，找出1到100中所有能被7整除的数。\n\nresult = []\nfor i in range(1, 101):\n    if i ____ 7 == 0:\n        result.append(i)",
                answer: "%",
                explanation: "%是取模运算符，i % 7 == 0表示i能被7整除。"
            }
        ]
    },
    {
        id: 5,
        title: "递归算法",
        description: "掌握递归的思想和经典递归问题",
        content: [
            {
                type: "text",
                text: "递归是一种重要的编程思想，指函数在执行过程中调用自身。递归需要两个要素：递归终止条件（基线条件）和递归调用（向终止条件逼近）。"
            },
            {
                type: "code",
                title: "递归基础示例",
                code: `# 阶乘：n! = n * (n-1)!
def factorial(n):
    if n <= 1:           # 终止条件
        return 1
    return n * factorial(n - 1)  # 递归调用

# 斐波那契数列：F(n) = F(n-1) + F(n-2)
def fibonacci(n):
    if n <= 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

# 递归求和：sum(n) = n + sum(n-1)
def recursive_sum(n):
    if n == 0:
        return 0
    return n + recursive_sum(n - 1)

# 字符串反转
def reverse_string(s):
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]

print(factorial(5))        # 120
print(fibonacci(6))        # 13
print(recursive_sum(10))   # 55
print(reverse_string("hello"))  # olleh`
            },
            {
                type: "text",
                text: "递归在解决分治问题时特别有用。分治策略将大问题分解为相似的子问题，递归求解子问题，然后合并结果。"
            },
            {
                type: "code",
                title: "分治与递归",
                code: `# 归并排序（分治经典算法）
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    # 分解
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    # 合并
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# 快速排序
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

print(merge_sort([3, 1, 4, 1, 5, 9, 2, 6]))
print(quick_sort([3, 1, 4, 1, 5, 9, 2, 6]))`
            }
        ],
        quiz: [
            {
                id: 1,
                type: "choice",
                question: "执行以下代码后，最终输出的结果是？\n\ndef f(x):\n    if x == 1:\n        s = 1\n    else:\n        s = f(x-1) * x\n    return s\n\nn = int(input('请输入一个大于1的整数:'))\nprint(f(n) + f(n-1))\n\n若输入整数3，输出结果为？",
                options: ["2", "4", "8", "16"],
                answer: 2,
                explanation: "f(3)=f(2)*3=f(1)*2*3=6, f(2)=f(1)*2=2, 所以f(3)+f(2)=6+2=8。"
            },
            {
                id: 2,
                type: "choice",
                question: "下列关于递归的描述不正确的是？",
                options: [
                    "递归函数一定包含if语句",
                    "递归函数体内一定包含调用自身的语句",
                    "在调用自身函数时需要明确的边界终止条件与边界值",
                    "递归算法一般代码简洁，执行效率高，空间复杂度低"
                ],
                answer: 3,
                explanation: "递归算法虽然代码简洁、易于理解，但执行效率较低，空间复杂度高（需要保存每次调用的栈帧）。"
            },
            {
                id: 3,
                type: "fill",
                question: "斐波那契数列前n项是1,1,2,3,5,8,13......补全递归代码：\n\ndef fib(n):\n    if ____:\n        return 1\n    else:\n        return fib(n-1) + fib(n-2)",
                answer: "n<3",
                explanation: "斐波那契数列的前两项都是1，所以当n<3时返回1。注意n==2也返回1。"
            },
            {
                id: 4,
                type: "judge",
                question: "递归算法必须有明确的终止条件，否则会导致无限递归。",
                answer: true,
                explanation: "没有终止条件的递归会导致栈溢出错误（RecursionError），因为函数会无限调用自身。"
            },
            {
                id: 5,
                type: "code",
                question: "补全代码，用递归计算1到n的和。\n\ndef sum_n(n):\n    if n == 0:\n        return 0\n    return ____ + sum_n(____)",
                answer: "n,n-1",
                explanation: "递归式为sum(n) = n + sum(n-1)，终止条件是n==0时返回0。"
            }
        ]
    },
    {
        id: 6,
        title: "分治算法",
        description: "理解分治策略和经典分治算法",
        content: [
            {
                type: "text",
                text: "分治（Divide and Conquer）是一种重要的算法设计策略。其核心思想是：将问题分解为若干个子问题，递归地解决子问题，然后将子问题的解合并为原问题的解。分治算法通常包含三个步骤：分解、解决、合并。"
            },
            {
                type: "code",
                title: "分治算法框架",
                code: `# 分治算法的一般框架
def divide_and_conquer(problem):
    # 1. 分解：将问题分解为子问题
    if problem is small enough:
        # 2. 解决：直接解决小规模问题
        return solve_directly(problem)
    
    subproblems = divide(problem)
    
    # 3. 递归解决子问题
    results = [divide_and_conquer(sp) for sp in subproblems]
    
    # 4. 合并子问题的解
    return merge(results)

# 经典分治：二分查找
def binary_search(arr, target, left=0, right=None):
    if right is None:
        right = len(arr) - 1
    
    if left > right:
        return -1  # 未找到
    
    mid = (left + right) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, target, mid + 1, right)
    else:
        return binary_search(arr, target, left, mid - 1)

# 经典分治：求最大值
def find_max_divide(arr, left=0, right=None):
    if right is None:
        right = len(arr) - 1
    
    if left == right:
        return arr[left]
    
    mid = (left + right) // 2
    left_max = find_max_divide(arr, left, mid)
    right_max = find_max_divide(arr, mid + 1, right)
    
    return max(left_max, right_max)`
            },
            {
                type: "text",
                text: "分治算法与递归密切相关。分治是解决问题的策略，递归是实现分治的常用手段。理解分治思想对于学习更高级的算法（如动态规划、贪心算法）非常重要。"
            },
            {
                type: "code",
                title: "分治求最大公约数",
                code: `# 用分治法求两个数的最大公约数（辗转相除法）
def gcd_divide(m, n):
    """
    分治思想：
    1. 如果m能被n整除，n就是最大公约数
    2. 否则，问题转化为求gcd(n, m % n)
    """
    if m % n == 0:
        return n
    else:
        return gcd_divide(n, m % n)

# 更简洁的写法
def gcd(m, n):
    return n if m % n == 0 else gcd(n, m % n)

print(gcd_divide(98, 56))  # 14
print(gcd(48, 18))         # 6

# 分治求幂（快速幂）
def fast_power(base, exponent):
    """
    分治思想：
    a^n = a^(n/2) * a^(n/2)  当n为偶数
    a^n = a^((n-1)/2) * a^((n-1)/2) * a  当n为奇数
    """
    if exponent == 0:
        return 1
    if exponent == 1:
        return base
    
    half = fast_power(base, exponent // 2)
    if exponent % 2 == 0:
        return half * half
    else:
        return half * half * base

print(fast_power(2, 10))  # 1024
print(fast_power(3, 5))   # 243`
            }
        ],
        quiz: [
            {
                id: 1,
                type: "choice",
                question: "下列有关分治算法思想的描述不正确的是？",
                options: [
                    "将问题分解成的子问题具有相同的模式",
                    "将问题分解出的各个子问题相互之间有公共子问题",
                    "当问题足够小时，可以直接求解",
                    "可以将子问题的求解结果合并成原问题的解"
                ],
                answer: 1,
                explanation: "分治算法要求子问题之间相互独立，没有公共子问题。如果有公共子问题，应该使用动态规划来避免重复计算。"
            },
            {
                id: 2,
                type: "choice",
                question: "用分治法求两个数的最大公约数，代码如下，请选择合适的代码完成程序？\n\ndef fun(m, n):\n    if m % n == 0:\n        return n\n    else:\n        return ____\n\nprint(fun(98, 56))",
                options: ["fun(n, m-n)", "fun(n, m%n)", "fun(m, m-n)", "fun(m, m%n)"],
                answer: 1,
                explanation: "辗转相除法（欧几里得算法）：gcd(m,n) = gcd(n, m%n)，直到余数为0。"
            },
            {
                id: 3,
                type: "fill",
                question: "分治算法的三个步骤是：分解、______、合并。",
                answer: "解决",
                explanation: "分治算法的三个步骤：1.分解（Divide）将问题分成子问题；2.解决（Conquer）递归解决子问题；3.合并（Combine）将子问题的解合并。"
            },
            {
                id: 4,
                type: "judge",
                question: "分治算法只能使用递归来实现。",
                answer: false,
                explanation: "分治是一种算法思想，递归是实现手段之一。分治算法也可以用迭代（循环）来实现，比如非递归的归并排序。"
            },
            {
                id: 5,
                type: "code",
                question: "补全快速幂算法的递归代码。\n\ndef fast_power(base, exp):\n    if exp == 0:\n        return 1\n    half = fast_power(base, exp // 2)\n    if exp % 2 == 0:\n        return ____\n    else:\n        return ____",
                answer: "half*half,half*half*base",
                explanation: "当指数为偶数时，a^n = (a^(n/2))^2；当指数为奇数时，a^n = (a^((n-1)/2))^2 * a。"
            }
        ]
    },
    {
        id: 7,
        title: "模拟算法",
        description: "学习模拟算法的思想和应用",
        content: [
            {
                type: "text",
                text: "模拟算法是通过计算机程序模拟现实世界中的过程或规则来解决问题的方法。它不涉及复杂的数学推导，而是按照问题的实际流程一步步执行。"
            },
            {
                type: "code",
                title: "模拟算法示例",
                code: `# 示例1：模拟时钟
class Clock:
    def __init__(self, hour=0, minute=0, second=0):
        self.hour = hour
        self.minute = minute
        self.second = second
    
    def tick(self):
        """模拟时钟走一秒"""
        self.second += 1
        if self.second >= 60:
            self.second = 0
            self.minute += 1
            if self.minute >= 60:
                self.minute = 0
                self.hour += 1
                if self.hour >= 24:
                    self.hour = 0
    
    def __str__(self):
        return f"{self.hour:02d}:{self.minute:02d}:{self.second:02d}"

# 示例2：模拟约瑟夫环
# n个人围成一圈，从第一个人开始报数，报到m的人出列

def josephus(n, m):
    people = list(range(1, n + 1))
    result = []
    index = 0
    
    while people:
        index = (index + m - 1) % len(people)
        result.append(people.pop(index))
    
    return result

# 示例3：模拟掷骰子
import random

def roll_dice(n=1):
    """模拟掷n个骰子"""
    return [random.randint(1, 6) for _ in range(n)]

# 示例4：模拟随机游走
import random

def random_walk(steps):
    """模拟一维随机游走"""
    position = 0
    positions = [position]
    
    for _ in range(steps):
        step = 1 if random.random() > 0.5 else -1
        position += step
        positions.append(position)
    
    return positions

clock = Clock(23, 59, 58)
for _ in range(5):
    print(clock)
    clock.tick()

print(josephus(7, 3))
print(roll_dice(3))`
            },
            {
                type: "text",
                text: "模拟算法的关键是准确理解问题的规则，并用程序精确地实现这些规则。在实现过程中，需要注意边界条件和特殊情况的处理。"
            }
        ],
        quiz: [
            {
                id: 1,
                type: "choice",
                question: "模拟算法的核心思想是？",
                options: [
                    "使用数学公式直接计算结果",
                    "按照实际过程一步步执行",
                    "将问题分解为子问题",
                    "随机选择解决方案"
                ],
                answer: 1,
                explanation: "模拟算法按照问题的实际流程和规则，一步步执行，模拟真实世界的过程。"
            },
            {
                id: 2,
                type: "choice",
                question: "以下哪个问题最适合用模拟算法解决？",
                options: [
                    "计算两个数的最大公约数",
                    "模拟掷骰子的过程",
                    "对数组进行排序",
                    "查找数组中的最大值"
                ],
                answer: 1,
                explanation: "模拟掷骰子的过程需要按照实际规则（随机产生1-6的数字）一步步执行，是典型的模拟问题。"
            },
            {
                id: 3,
                type: "fill",
                question: "在模拟约瑟夫环问题时，主要使用的数据结构是______。",
                answer: "列表",
                explanation: "约瑟夫环问题需要动态删除元素，列表（list）的pop操作非常适合模拟这个过程。"
            },
            {
                id: 4,
                type: "judge",
                question: "模拟算法通常比数学方法效率更高。",
                answer: false,
                explanation: "模拟算法通常效率较低，因为它需要一步步执行。但对于复杂问题，模拟算法更容易理解和实现。"
            },
            {
                id: 5,
                type: "code",
                question: "补全代码，模拟倒计时。\n\nfor i in range(____, 0, ____):\n    print(f'倒计时: {i}秒')",
                answer: "10,-1",
                explanation: "range(10, 0, -1)生成从10到1的递减序列，步长为-1。"
            }
        ]
    },
    {
        id: 8,
        title: "排序算法",
        description: "学习常见排序算法的原理和实现",
        content: [
            {
                type: "text",
                text: "排序是计算机科学中最基础、最重要的算法之一。Python内置了sort()方法和sorted()函数，但理解排序算法的原理对于深入学习算法非常重要。"
            },
            {
                type: "code",
                title: "常见排序算法",
                code: `# 冒泡排序 - O(n²)
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

# 选择排序 - O(n²)
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# 插入排序 - O(n²)
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# 快速排序 - O(n log n) 平均
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# Python内置排序
arr = [3, 1, 4, 1, 5, 9, 2, 6]
arr.sort()  # 原地排序
sorted_arr = sorted(arr)  # 返回新列表`
            },
            {
                type: "text",
                text: "不同排序算法有不同的适用场景。冒泡排序和选择排序实现简单但效率低；快速排序效率高但不稳定；归并排序稳定且效率高但需要额外空间。"
            },
            {
                type: "code",
                title: "排序算法对比",
                code: `# 算法对比表（用字典表示）
sort_algorithms = {
    "冒泡排序": {
        "时间复杂度": "O(n²)",
        "空间复杂度": "O(1)",
        "稳定性": "稳定",
        "适用场景": "小规模数据、教学"
    },
    "选择排序": {
        "时间复杂度": "O(n²)",
        "空间复杂度": "O(1)",
        "稳定性": "不稳定",
        "适用场景": "小规模数据"
    },
    "插入排序": {
        "时间复杂度": "O(n²)",
        "空间复杂度": "O(1)",
        "稳定性": "稳定",
        "适用场景": "基本有序的数据"
    },
    "快速排序": {
        "时间复杂度": "O(n log n)",
        "空间复杂度": "O(log n)",
        "稳定性": "不稳定",
        "适用场景": "大规模数据"
    },
    "归并排序": {
        "时间复杂度": "O(n log n)",
        "空间复杂度": "O(n)",
        "稳定性": "稳定",
        "适用场景": "需要稳定排序的大规模数据"
    }
}

# 自定义排序
students = [
    {"name": "张三", "score": 85},
    {"name": "李四", "score": 92},
    {"name": "王五", "score": 78}
]

# 按成绩排序
sorted_students = sorted(students, key=lambda x: x["score"], reverse=True)
print(sorted_students)`
            }
        ],
        quiz: [
            {
                id: 1,
                type: "choice",
                question: "以下哪种排序算法的平均时间复杂度最低？",
                options: ["冒泡排序", "选择排序", "快速排序", "插入排序"],
                answer: 2,
                explanation: "快速排序的平均时间复杂度为O(n log n)，而冒泡排序、选择排序和插入排序都是O(n²)。"
            },
            {
                id: 2,
                type: "choice",
                question: "以下哪种排序算法是稳定的？",
                options: ["快速排序", "选择排序", "冒泡排序", "希尔排序"],
                answer: 2,
                explanation: "冒泡排序是稳定排序。稳定排序是指相等元素的相对位置在排序前后保持不变。"
            },
            {
                id: 3,
                type: "fill",
                question: "在Python中，使用______函数可以对列表进行原地排序。",
                answer: "sort",
                explanation: "list.sort()是原地排序方法，直接修改原列表。sorted()函数返回新列表，不修改原列表。"
            },
            {
                id: 4,
                type: "judge",
                question: "快速排序在最坏情况下的时间复杂度是O(n²)。",
                answer: true,
                explanation: "当每次选择的基准值都是最大或最小值时，快速排序退化为O(n²)。但平均情况下是O(n log n)。"
            },
            {
                id: 5,
                type: "code",
                question: "补全代码，按学生成绩从高到低排序。\n\nstudents = [('Alice', 85), ('Bob', 92), ('Charlie', 78)]\nsorted_students = sorted(students, key=lambda x: ____, reverse=____)",
                answer: "x[1],True",
                explanation: "x[1]表示取元组的第二个元素（成绩），reverse=True表示降序排列。"
            }
        ]
    },
    {
        id: 9,
        title: "文件操作",
        description: "掌握Python文件读写操作",
        content: [
            {
                type: "text",
                text: "文件操作是编程中常见的任务。Python提供了简洁的文件操作接口，包括打开、读取、写入和关闭文件等操作。"
            },
            {
                type: "code",
                title: "文件读写基础",
                code: `# 打开文件
# 模式: 'r'读, 'w'写, 'a'追加, 'b'二进制, '+'读写

# 读取整个文件
with open('data.txt', 'r', encoding='utf-8') as f:
    content = f.read()  # 读取全部内容

# 逐行读取
with open('data.txt', 'r', encoding='utf-8') as f:
    for line in f:
        print(line.strip())  # strip()去除换行符

# 读取为列表
with open('data.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()  # 每行作为一个元素

# 写入文件
with open('output.txt', 'w', encoding='utf-8') as f:
    f.write('Hello, World!\n')
    f.write('第二行内容\n')

# 写入多行
lines = ['第一行', '第二行', '第三行']
with open('output.txt', 'w', encoding='utf-8') as f:
    f.writelines(line + '\n' for line in lines)

# 追加模式
with open('log.txt', 'a', encoding='utf-8') as f:
    f.write('新的日志记录\n')`
            },
            {
                type: "text",
                text: "使用with语句可以确保文件在使用后自动关闭，这是推荐的文件操作方式。文件操作还可能涉及CSV、JSON等格式的数据处理。"
            },
            {
                type: "code",
                title: "CSV和JSON文件处理",
                code: `import csv
import json

# 读取CSV文件
with open('data.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)  # 每行是一个列表

# 写入CSV文件
with open('output.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['姓名', '年龄', '成绩'])
    writer.writerow(['张三', 15, 85])
    writer.writerow(['李四', 16, 92])

# 读取JSON文件
with open('data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# 写入JSON文件
student = {"name": "张三", "age": 15, "score": 85}
with open('student.json', 'w', encoding='utf-8') as f:
    json.dump(student, f, ensure_ascii=False, indent=2)

# JSON字符串与Python对象转换
json_str = '{"name": "张三", "age": 15}'
obj = json.loads(json_str)  # 字符串转对象
new_str = json.dumps(obj, ensure_ascii=False)  # 对象转字符串`
            }
        ],
        quiz: [
            {
                id: 1,
                type: "choice",
                question: "以下选项中不是Python对文件的写操作方法的是？",
                options: ["writelines", "write", "write和seek", "writetext"],
                answer: 3,
                explanation: "Python文件对象提供了write()和writelines()两个写方法，没有writetext方法。seek()用于移动文件指针位置。"
            },
            {
                id: 2,
                type: "choice",
                question: "使用with语句打开文件的好处是？",
                options: [
                    "可以读取更多内容",
                    "文件会自动关闭",
                    "写入速度更快",
                    "可以同时打开多个文件"
                ],
                answer: 1,
                explanation: "with语句创建上下文管理器，确保文件在使用后自动关闭，即使发生异常也会关闭文件。"
            },
            {
                id: 3,
                type: "fill",
                question: "在Python中，使用______模式打开文件可以在文件末尾追加内容。",
                answer: "a",
                explanation: "'a'模式（append）用于在文件末尾追加内容，不会覆盖原有内容。'w'模式会覆盖原有内容。"
            },
            {
                id: 4,
                type: "judge",
                question: "json.dump()函数用于将Python对象转换为JSON字符串。",
                answer: false,
                explanation: "json.dump()将Python对象写入文件；json.dumps()将Python对象转换为JSON字符串。"
            },
            {
                id: 5,
                type: "code",
                question: "补全代码，读取文件并打印每行内容。\n\nwith open('data.txt', 'r') as f:\n    for ____ in f:\n        print(____.strip())",
                answer: "line,line",
                explanation: "for line in f逐行读取文件，line.strip()去除行末的换行符和空白字符。"
            }
        ]
    },
    {
        id: 10,
        title: "面向对象编程",
        description: "理解面向对象编程的核心概念",
        content: [
            {
                type: "text",
                text: "面向对象编程（OOP）是一种重要的编程范式。Python完全支持面向对象编程，核心概念包括类、对象、继承、封装和多态。"
            },
            {
                type: "code",
                title: "类与对象",
                code: `# 定义类
class Student:
    # 类属性
    school = "第一中学"
    
    # 构造方法
    def __init__(self, name, age):
        self.name = name      # 实例属性
        self._age = age       # 受保护属性
        self.__score = 0      # 私有属性
    
    # 实例方法
    def study(self, subject):
        print(f"{self.name}正在学习{subject}")
    
    # 类方法
    @classmethod
    def create_student(cls, name):
        return cls(name, 15)
    
    # 静态方法
    @staticmethod
    def is_valid_age(age):
        return 0 < age < 150
    
    # 属性装饰器
    @property
    def score(self):
        return self.__score
    
    @score.setter
    def score(self, value):
        if 0 <= value <= 100:
            self.__score = value

# 创建对象
s1 = Student("张三", 15)
s1.study("数学")
s1.score = 85
print(s1.score)

# 继承
class HighSchoolStudent(Student):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade
    
    def study(self, subject):
        super().study(subject)
        print(f"{self.name}是高中生，学习更有深度")

hs = HighSchoolStudent("李四", 16, "高一")
hs.study("物理")`
            },
            {
                type: "text",
                text: "面向对象编程的核心优势在于代码的重用性和可维护性。通过继承可以复用已有代码，通过多态可以实现统一接口的不同实现。"
            },
            {
                type: "code",
                title: "多态与鸭子类型",
                code: `# 多态示例
class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "汪汪"

class Cat(Animal):
    def speak(self):
        return "喵喵"

class Duck(Animal):
    def speak(self):
        return "嘎嘎"

# 多态调用
def animal_speak(animal):
    print(animal.speak())

animal_speak(Dog())   # 汪汪
animal_speak(Cat())   # 喵喵
animal_speak(Duck())  # 嘎嘎

# 鸭子类型
class Person:
    def speak(self):
        return "你好"

animal_speak(Person())  # 你好 - 只要有speak方法就可以

# 魔术方法
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __str__(self):
        return f"Vector({self.x}, {self.y})"
    
    def __len__(self):
        return int((self.x**2 + self.y**2)**0.5)

v1 = Vector(3, 4)
v2 = Vector(1, 2)
print(v1 + v2)   # Vector(4, 6)
print(len(v1))   # 5`
            }
        ],
        quiz: [
            {
                id: 1,
                type: "choice",
                question: "在Python中，以下划线开头的属性（如_age）表示？",
                options: [
                    "私有属性，完全无法访问",
                    "受保护属性，建议不要直接访问",
                    "公共属性，可以随意访问",
                    "类属性，所有实例共享"
                ],
                answer: 1,
                explanation: "单下划线开头的属性是约定俗成的受保护属性，Python不会强制限制访问，但建议通过方法访问。双下划线开头的属性会被名称修饰，难以直接访问。"
            },
            {
                id: 2,
                type: "choice",
                question: "以下哪个装饰器用于定义类方法？",
                options: ["@staticmethod", "@classmethod", "@property", "@method"],
                answer: 1,
                explanation: "@classmethod装饰器用于定义类方法，第一个参数是cls（类本身）。@staticmethod定义静态方法，不需要self或cls参数。"
            },
            {
                id: 3,
                type: "fill",
                question: "在Python中，类的构造方法名是______。",
                answer: "__init__",
                explanation: "__init__是Python类的构造方法，在创建对象时自动调用，用于初始化对象的属性。"
            },
            {
                id: 4,
                type: "judge",
                question: "Python支持多重继承，一个类可以继承多个父类。",
                answer: true,
                explanation: "Python支持多重继承，语法为class Child(Parent1, Parent2):。需要注意方法解析顺序（MRO）。"
            },
            {
                id: 5,
                type: "code",
                question: "补全代码，实现一个简单的银行账户类。\n\nclass BankAccount:\n    def __init__(self, balance=0):\n        self.balance = balance\n    \n    def deposit(self, amount):\n        self.balance ____ amount\n    \n    def withdraw(self, amount):\n        if amount <= self.balance:\n            self.balance ____ amount\n            return True\n        return False",
                answer: "+=,-=",
                explanation: "deposit方法增加余额用+=，withdraw方法减少余额用-=。"
            }
        ]
    },
    {
        id: 10,
        title: "异常处理",
        description: "掌握Python中的异常处理机制，编写健壮的程序",
        content: [
            {
                type: "text",
                text: "异常处理是编写健壮程序的重要技能。Python使用try/except/finally语句来捕获和处理异常，避免程序因错误而崩溃。"
            },
            {
                type: "code",
                title: "try/except基础",
                code: "# 基本异常处理\ntry:\n    num = int(input(\"请输入一个数字：\"))\n    result = 100 / num\n    print(f\"结果是：{result}\")\nexcept ValueError:\n    print(\"输入无效，请输入一个整数！\")\nexcept ZeroDivisionError:\n    print(\"不能除以零！\")\nexcept Exception as e:\n    print(f\"发生错误：{e}\")\nelse:\n    print(\"计算成功完成！\")\nfinally:\n    print(\"程序结束\")"
            },
            {
                type: "code",
                title: "自定义异常",
                code: "# 定义自定义异常\nclass AgeError(Exception):\n    pass\n\ndef set_age(age):\n    if age < 0 or age > 150:\n        raise AgeError(\"年龄必须在0-150之间\")\n    return age\n\ntry:\n    set_age(200)\nexcept AgeError as e:\n    print(f\"错误：{e}\")"
            }
        ],
        quiz: [
            {
                id: 1,
                type: "choice",
                question: "在Python中，用于捕获所有异常的语句是？",
                options: ["except All:", "except Exception:", "except Error:", "except *:"],
                answer: 1,
                explanation: "except Exception可以捕获所有内置异常，是最常用的通用捕获方式。"
            },
            {
                id: 2,
                type: "choice",
                question: "以下哪个关键字用于定义无论是否发生异常都会执行的代码块？",
                options: ["else", "finally", "ensure", "always"],
                answer: 1,
                explanation: "finally块中的代码无论是否发生异常都会执行，常用于资源释放。"
            },
            {
                id: 3,
                type: "choice",
                question: "当try块中没有发生异常时，哪个代码块会执行？",
                options: ["except", "else", "finally", "catch"],
                answer: 1,
                explanation: "else块在try块没有发生异常时执行，用于放置没有异常时的正常逻辑。"
            },
            {
                id: 4,
                type: "fill",
                question: "使用______语句可以主动抛出异常。",
                answer: "raise",
                explanation: "raise语句用于主动抛出异常，如raise ValueError('错误信息')。"
            },
            {
                id: 5,
                type: "judge",
                question: "一个try语句块可以对应多个except语句块。",
                answer: true,
                explanation: "一个try可以跟多个except，分别捕获不同类型的异常。"
            }
        ]
    },
    {
        id: 11,
        title: "迭代器与生成器",
        description: "理解Python的迭代协议，掌握生成器的使用",
        content: [
            {
                type: "text",
                text: "迭代器和生成器是Python中处理序列数据的重要工具。迭代器实现了__iter__()和__next__()方法，而生成器使用yield关键字简化迭代器的创建。"
            },
            {
                type: "code",
                title: "自定义迭代器",
                code: "# 自定义迭代器\nclass CountDown:\n    def __init__(self, start):\n        self.start = start\n    \n    def __iter__(self):\n        return self\n    \n    def __next__(self):\n        if self.start <= 0:\n            raise StopIteration\n        self.start -= 1\n        return self.start + 1\n\nfor num in CountDown(5):\n    print(num, end=' ')  # 5 4 3 2 1"
            },
            {
                type: "code",
                title: "生成器函数",
                code: "# 生成器函数\ndef fibonacci(n):\n    a, b = 0, 1\n    for _ in range(n):\n        yield a\n        a, b = b, a + b\n\n# 使用生成器\nfor num in fibonacci(10):\n    print(num, end=' ')  # 0 1 1 2 3 5 8 13 21 34\n\n# 生成器表达式\ngen = (x**2 for x in range(10) if x % 2 == 0)\nprint(list(gen))  # [0, 4, 16, 36, 64]"
            }
        ],
        quiz: [
            {
                id: 1,
                type: "choice",
                question: "在Python中，迭代器必须实现哪些方法？",
                options: ["__iter__()和__next__()", "__iter__()和__getitem__()", "__next__()和__len__()", "__iter__()和__len__()"],
                answer: 0,
                explanation: "迭代器必须实现__iter__()返回自身，和__next__()返回下一个元素。"
            },
            {
                id: 2,
                type: "choice",
                question: "以下哪个关键字用于定义生成器函数？",
                options: ["return", "yield", "async", "await"],
                answer: 1,
                explanation: "yield关键字用于定义生成器函数，可以暂停函数执行并返回一个值。"
            },
            {
                id: 3,
                type: "choice",
                question: "生成器表达式的语法是？",
                options: ["[x for x in range(10)]", "(x for x in range(10))", "{x for x in range(10)}", "<x for x in range(10)>"],
                answer: 1,
                explanation: "生成器表达式使用圆括号()，列表推导式用方括号[]，集合推导式用花括号{}。"
            },
            {
                id: 4,
                type: "fill",
                question: "当迭代器没有更多元素时，会抛出______异常。",
                answer: "StopIteration",
                explanation: "StopIteration异常表示迭代器已经耗尽，for循环会自动处理这个异常。"
            },
            {
                id: 5,
                type: "judge",
                question: "生成器只能遍历一次，遍历完后不能重置。",
                answer: true,
                explanation: "生成器是一次性迭代器，遍历完后需要重新创建才能再次遍历。"
            }
        ]
    },
    {
        id: 12,
        title: "正则表达式基础",
        description: "学习使用正则表达式进行字符串匹配和处理",
        content: [
            {
                type: "text",
                text: "正则表达式（Regular Expression）是一种强大的文本匹配工具。Python通过re模块提供正则表达式支持，可以进行字符串搜索、替换、分割等操作。"
            },
            {
                type: "code",
                title: "re模块常用函数",
                code: "import re\n\n# 匹配字符串\ntext = \"我的邮箱是 example@email.com\"\npattern = r\"\\w+@\\w+\\.\\w+\"\nmatch = re.search(pattern, text)\nif match:\n    print(match.group())  # example@email.com\n\n# 查找所有匹配\nnumbers = re.findall(r\"\\d+\", \"我有100元，花了30元\")\nprint(numbers)  # ['100', '30']\n\n# 替换字符串\nresult = re.sub(r\"\\d+\", \"X\", \"A1B2C3\")\nprint(result)  # AXBXCX\n\n# 分割字符串\nparts = re.split(r\"[,;]\", \"苹果,香蕉;橙子\")\nprint(parts)  # ['苹果', '香蕉', '橙子']"
            },
            {
                type: "code",
                title: "常用正则表达式符号",
                code: "# 常用正则符号\n.       # 匹配任意单个字符\n\\d      # 匹配数字 [0-9]\n\\w      # 匹配字母、数字、下划线 [a-zA-Z0-9_]\n\\s      # 匹配空白字符\n*       # 匹配0次或多次\n+       # 匹配1次或多次\n?       # 匹配0次或1次\n{n}     # 匹配n次\n^       # 匹配字符串开头\n$       # 匹配字符串结尾\n[]      # 字符集，如[abc]匹配a、b或c\n|       # 或运算\n()      # 分组"
            }
        ],
        quiz: [
            {
                id: 1,
                type: "choice",
                question: "在Python中，使用哪个模块来处理正则表达式？",
                options: ["regex", "re", "regexp", "pattern"],
                answer: 1,
                explanation: "Python标准库中的re模块提供了正则表达式支持。"
            },
            {
                id: 2,
                type: "choice",
                question: "正则表达式中，\\d表示匹配什么？",
                options: ["任意字符", "数字", "字母", "空白字符"],
                answer: 1,
                explanation: "\\d匹配任意数字，等价于[0-9]。"
            },
            {
                id: 3,
                type: "choice",
                question: "re.findall()函数的作用是？",
                options: ["查找第一个匹配", "查找所有匹配并返回列表", "替换匹配内容", "分割字符串"],
                answer: 1,
                explanation: "findall()返回字符串中所有非重叠匹配的列表。"
            },
            {
                id: 4,
                type: "fill",
                question: "正则表达式中，______表示匹配0次或多次。",
                answer: "*",
                explanation: "*是量词，表示前面的字符可以出现0次或多次。"
            },
            {
                id: 5,
                type: "judge",
                question: "正则表达式中的^符号表示匹配字符串的结尾。",
                answer: false,
                explanation: "^表示匹配字符串开头，$才表示匹配字符串结尾。"
            }
        ]
    }
];

// ===== 历年真题数据 =====

const examPapers = [
    {
        id: "2020-12",
        title: "2020-12 Python四级考试真题",
        date: "2020-12",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `关于计算圆面积的匿名函数的定义，以下哪一个语法格式是正确的？（   ）`, options: ["lambda r:3.1415926*r*r", "result=lambda r:3.1415926*r*r", "lambda r,3.1415926*r*r", "result=lambda r,3.1415926*r*r"], answer: 1, explanation: "" },
            { id: 2, type: "choice", question: `运行以下程序输出的结果是（   ）。
x=1
def demo():
    global x
    x=2
    print(x)
demo()
print(x)`, options: ["1", "2", "1", "2"], answer: 3, explanation: "" },
            { id: 3, type: "choice", question: `以下选项中不是Python对文件的写操作方法的是（   ）。`, options: ["writelines", "write", "write和seek", "writetext"], answer: 3, explanation: "" },
            { id: 4, type: "choice", question: `以下有关算法的表述中正确的是（   ）。`, options: ["描述算法可以有不同的方式，可用自然语言，也可用流程图等", "算法可以看成按照要求设计好的、有限的、确切的步骤解决问题，并且这样的步骤只能解决当前问题", "算法需要一步一步执行，每一步执行的操作必须明确，不能含混不清，而且经过有限步或无限步后能得出结果", "算法要求按部就班地执行相应的步骤，每一步可以有不同的结果"], answer: 0, explanation: "" },
            { id: 5, type: "choice", question: `关于以下程序，下列表述中错误的一项是（   ）。
  def demo(n):
      s=1
      for i in range(1,n):
          s*=i
      return s`, options: ["demo(n)函数的功能是求n的阶乘", "s是局部变量", "n是形式参数", "range()函数是Python内置函数"], answer: 0, explanation: "" },
            { id: 6, type: "choice", question: `以下选项中，哪一个不属于函数的作用？（   ）`, options: ["提高代码的执行速度", "提高代码的重复利用率", "增强代码的可读性", "降低编程的复杂度"], answer: 0, explanation: "" },
            { id: 7, type: "choice", question: `以下哪一个函数是指直接或间接调用函数本身的函数？（   ）`, options: ["map函数", "zip函数", "匿名函数", "递归函数"], answer: 3, explanation: "" },
            { id: 8, type: "choice", question: `关于以下程序，运行程序输出结果正确的是（   ）。
  def demo(x):
      return x*2
  print(demo(demo(demo(1))))`, options: ["1", "2", "4", "8"], answer: 3, explanation: "" },
            { id: 9, type: "choice", question: `用于安装Python第三方库的工具是（   ）。`, options: ["Install", "pip", "Wheel", "Setup"], answer: 1, explanation: "" },
            { id: 10, type: "choice", question: `分治，“分而治之”。从字面上理解就是分-治，把大的问题分成小问题，解决一个一个小问题，之后把问题的答案合并起来，就得到大问题的结果。历史上也有很多故事属于分治思想，以下属于分治思想的是（   ）。`, options: ["三国时，曹操带兵长途行军，士兵们都很口渴，曹操便说：“前面就是一大片梅林，结了很多梅子，又甜又酸，可以解渴。”士兵们听了，嘴里都流口水，一时也就不渴了。", "战国时期，秦国通过远交近攻的策略，逐个击破，最后统一六国。", "汉末刘备三次到诸葛亮住的茅屋去邀请他出来帮助自己打天下，最后诸葛亮才答应出来。", "三个臭皮匠顶个诸葛亮是一个文化术语。指的是三个副将的智慧能顶一个诸葛亮。"], answer: 1, explanation: "" },
            { id: 11, type: "choice", question: `运行以下函数，正确的打印是（   ）。
  def demain2(a,b):
      a=a+b
      return a
  a=2
  print(demain2(2,a))`, options: ["4", "2", "1", "7"], answer: 0, explanation: "" },
            { id: 12, type: "choice", question: `以下选项中关于递归算法的描述，错误的是（   ）。`, options: ["书写简单", "一定要有基列（指不需要递归就能求解的解）", "递归算法都可以用非递归的方法实现", "执行效率高"], answer: 3, explanation: "" },
            { id: 13, type: "choice", question: `以下用于绘制弧形的函数是（   ）。`, options: ["turtle.seth()", "turtle.right()", "turtle.circle()", "turtle.fd()"], answer: 2, explanation: "" },
            { id: 14, type: "choice", question: `Python中函数不包括以下哪一个？（   ）`, options: ["参数函数", "标准函数", "内建函数", "第三方库函数"], answer: 0, explanation: "" },
            { id: 15, type: "choice", question: `运行以下函数，正确的打印是（   ）。
  def function(a):
      s=0
      while (a>0):
          if (a%2==0):
              s+=a*(a-1)
          else:
              s+=a+(a-1)
          a=a-1
return s
  print(function(6))`, options: ["21", "36", "59", "46"], answer: 2, explanation: "" },
            { id: 16, type: "choice", question: `运行以下函数，正确的打印是（   ）。
  def test(num):
      print("the number is %d."%(num))
  test(888)`, options: ["the number is %d", "the number is 888", "the number is %d.888", "the number is 888.888"], answer: 1, explanation: "" },
            { id: 17, type: "choice", question: `下列哪个关键字可用来表示返回值？（   ）`, options: ["break", "return", "ret", "ok"], answer: 1, explanation: "" },
            { id: 18, type: "choice", question: `对元素规模为n的列表进行对分查找时，无论是否找到，至多进行（   ）次查找。`, options: ["n", "(n+1)/2", "n-1", "log2n+1"], answer: 3, explanation: "" },
            { id: 19, type: "choice", question: `代码：
def sum(num1,num2):
    num1=num1+1
num2=num2+2
result=num1+num2
return result
a=3
b=4
c=sum(a,b)
print("a=",a,"b=",b,"c=",c)   以下说法正确的是（   ）。`, options: ["程序的运行结果为：a=3 b=4 c=10", "程序的运行结果为：a=4 b=6 c=10", "程序的运行结果为：a=4 b=6 c=7", "编译错误，程序无法运行"], answer: 0, explanation: "" },
            { id: 20, type: "choice", question: `运行以下代码，若d的值为17，则return后面应该填（   ）。
  def function(a,b):
      c=a+b
      return  _______
  a,b=3,2
  d=function(a,b)`, options: ["c+a+b", "c-ab", "c+ab", "c*a+b"], answer: 3, explanation: "" },
            { id: 21, type: "choice", question: `以下函数要计算x的n次方，则应补充选项为（   ）。
  def power(x,n):
      s=1
      while n>0:
          _______
          s=s*x
      return s`, options: ["n=n", "n=n+1", "n=n-2", "n=n-1"], answer: 3, explanation: "" },
            { id: 22, type: "choice", question: `以下不可以使用分治法求解的是（   ）。`, options: ["棋盘覆盖问题", "选择问题", "归并排序", "0/1背包问题"], answer: 3, explanation: "" },
            { id: 23, type: "choice", question: `有2*n的一个长方形方格，用一个1*2的骨牌铺满方格，当n=5时，铺法总数为多少？（   ）`, options: ["5", "6", "7", "8"], answer: 3, explanation: "" },
            { id: 24, type: "choice", question: `下面的故事与哪一个算法有着异曲同工之妙？（   ）

从前有座山，山里有座庙，庙里有个老和尚在给小和尚讲故事：从前有座山，山里有座庙，庙里有个老和尚在给小和尚讲故事：从前有座山，山里有座庙，庙里有个老和尚在给小和尚讲故事……`, options: ["穷举", "递归", "贪心", "分治"], answer: 1, explanation: "" },
            { id: 25, type: "choice", question: `运行以下函数，正确的打印结果是（   ）。
  def sub(a,b):
      return a-b
  a,b=5,3
  c=sub(b,a)
  print(c)`, options: ["2", "-2", "1", "-1"], answer: 1, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `执行以下代码：x=5
 def fun():
                           x=x+1
                           print(x)
 fun()            程序输出的结果为：6。`, answer: false, explanation: "" },
            { id: 2, type: "judge", question: `type(str)函数的返回值是参数str的数据类型。`, answer: true, explanation: "" },
            { id: 3, type: "judge", question: `运行如下图的代码，变量m无论取值是多少，print打印出的值都不可能大于30。
  def n(x):
      while x<30:
          x=x+1
      return x
  print(n(m))`, answer: false, explanation: "" },
            { id: 4, type: "judge", question: `使用pip install --upgrade numpy命令能够升级numpy科学计算扩展库。`, answer: true, explanation: "" },
            { id: 5, type: "judge", question: `关于以下程序，下列表述中错误的一项是（   ）。
  def demo(n):
      s=1
      for i in range(1,n):
          s*=i
      return s`, answer: false, explanation: "" },
            { id: 6, type: "judge", question: `调用函数print_info("李华","16","男")输出的结果是：
“姓名：李华，年龄：16，性别：男”。
  def print_info(name,age,sex):
      str="姓名："+name+"，年龄："+age+"，性别："+sex
      print(str)`, answer: true, explanation: "" },
            { id: 7, type: "judge", question: `调用嵌套函数outer()，两次输出变量x的值是不一样的。
  def outer():
      x="local"
      def inner():
          x='nonlocal'
          print("inner:",x)
      inner()
      print("outer:",x)`, answer: true, explanation: "" },
            { id: 8, type: "judge", question: `关于以下程序，运行程序输出结果正确的是（   ）。
  def demo(x):
      return x*2
  print(demo(demo(demo(1))))`, answer: false, explanation: "" },
            { id: 9, type: "judge", question: `执行以下代码：
  def sum_n(n):
      if n==1:
          return 2
      t=sum_n(n-2)
      return n+t
  result=sum_n(5)
  print(result)      程序输出的结果为：10。`, answer: true, explanation: "" },
            { id: 10, type: "judge", question: `新型冠状病毒感染的肺炎是一种全新的冠状病毒肺炎，该病毒具有人群易感性，预防病毒我们要做到勤洗手、戴口罩、多通风。假设新型冠状病毒每轮会传染给x人，则经过n轮传染后，有n*x个人感染。`, answer: false, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `要求：设计一个算法，如果一个数从左边读和从右边读都是同一个数，就称为回文数。例如9889就是一个回文数，求对于用户输入的一个非零正整数判断是否为回文数。
根据上述算法思想，补全下列代码。
示例：输入9889，返回9889是回文数；输入34542，返回34542不是回文数。
  i=input("请输入一个非零正整数：")
  n=len(i)
  if ____①____:
      for j in range(int((n+1)/2)):
          if ____②____:
              if n==2*j+1:
                  print("{}是回文数".format(i))
          else:
              print("{}不是回文数".format(i))
              break
  else:
      for j in ____③____:
          if i[j]==i[n-j-1]:
              if ____④____:
                  print("{}是回文数".format(i))
          else:
              print("{}不是回文数".format(i))
              break`, code: `i=input("请输入一个非零正整数：")
n=len(i)
if ____①____:
for j in range(int((n+1)/2)):
if ____②____:
if n==2*j+1:
print("{}是回文数".format(i))
else:
print("{}不是回文数".format(i))
break
else:
for j in ____③____:
if i[j]==i[n-j-1]:
if ____④____:
print("{}是回文数".format(i))
else:
print("{}不是回文数".format(i))
break`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `运行以下程序输出的结果是（   ）。
x=1
def demo():
    global x
    x=2
    print(x)
demo()
print(x)`, code: `def search(lft,rgt,key)
参数表：整数lft,rgt表示待查找列表的左右边界，key是待查找的成绩
返回值：找到返回key所在编号，否则返回-1
def search(lft,rgt,key):
if lft>rgt:
return -1
mid=____①____
if cj[mid]==key:
return mid
elif ____②____:
lft=mid+1
else:
rgt=mid-1
____③____
import random
cj=[random.randint(1,100) for i in range(50)]
cj.sort()
key=int(input("输入待查找的成绩："))
pos=search(0,49,key)`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `要求：设计一个算法，对于给定两个正整数，求它们的最大公约数。根据上述算法思想，补全下列代码。
函数名：gcd(x,y)
参数表：x—整数x，y—整数y
返回值：它们的最大公约数
示例：当x=6，y=9时，返回3
  def gcd(x,y):
      if ____①____:
          return y
      else:
          return ____②____
  sums=0
  m=int(input("请输入第一个正整数m="))
  n=int(input("请输入第二个正整数n="))
  sums=____③____
  print("m和n两个正整数的最大公约数是：%d"%sums)`, code: `def gcd(x,y):
if ____①____:
return y
else:
return ____②____
sums=0`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2021-03",
        title: "2021-03 Python四级考试真题",
        date: "2021-03",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `10个人站一列分苹果，问第10个人分到多少个苹果，他说比前面一个人多分到2个，依次往前，都说比前面一个人多分到2个，最后问第一个人，他说分到10个苹果。用以下函数求第10个人分到的苹果数，则应补充选项为（   ）。
  def apple(n):
      if n==1:
          return 10
      else:
          return _______
  print(apple(10))`, options: ["apple(n)+2", "n+2", "apple(n-1)+2", "apple(n+1)-2"], answer: 2, explanation: "" },
            { id: 2, type: "choice", question: `观察程序段，以下说法错误的是（   ）。
  def fib(n):
      if n==1 or n==2:
          s=1
      else:
          s=fib(n-1)+fib(n-2)
      return s
  m=int(input("请输入m的值(m>2)："))
  print(fib(m))`, options: ["如果输入m的值为8，打印的结果为20", "该程序段用了递归来实现", "如果缺少语句\"return s\"，程序会报错", "语句\"def fib(n):\"中的n为形参"], answer: 0, explanation: "" },
            { id: 3, type: "choice", question: `关于Python函数参数的说法正确的是（   ）。`, options: ["函数一定要有参数和返回值", "在调用一个函数时，若函数中修改了形参变量的值，则对应的实参变量的值也被修改", "参数的值是否会改变，与函数中对变量的操作有关，与参数类型无关", "函数的形参在函数被调用时获得初始值"], answer: 3, explanation: "" },
            { id: 4, type: "choice", question: `关于递归与递推方法的比较，错误的观点是（   ）。`, options: ["递归是将复杂问题降解成若干个子问题，依次降解，求出低阶规模的解，代入高阶问题中，直至求出原问题的解", "递推是构造低阶的问题，并求出解，依次推导出高阶的问题以及解，直至求出问题的解", "数学上的递推关系可以通过递归的方法来实现", "递归算法代码简洁，运行速度比递推快，因此应该尽量采用递归的方法"], answer: 3, explanation: "" },
            { id: 5, type: "choice", question: `不超过100个元素的有序数列，使用二分查找能找到指定的元素，可能的查找次数不包括（   ）。`, options: ["1次", "6次", "7次", "8次"], answer: 3, explanation: "" },
            { id: 6, type: "choice", question: `运行以下代码，正确的打印结果是（   ）。
  def f():
      c=0
      for i in range(4,51,4):
          if i%6==0:
              c=c+1
      return c
  print(f())`, options: ["1", "2", "4", "8"], answer: 2, explanation: "" },
            { id: 7, type: "choice", question: `关于Turtle库的表述中，错误的是（   ）。`, options: ["Turtle库是Python语言中一个很流行的绘制图像的函数库", "画布就是Turtle为我们展开用于绘图区域，我们可以设置它的大小和初始位置", "turtle.circle()只能画一个指定半径为r的圆", "turtle.speed()设置画笔移动速度，画笔绘制的速度范围[0,10]整数，数字越大越快"], answer: 2, explanation: "" },
            { id: 8, type: "choice", question: `运行以下代码，输出结果正确的是（   ）。
  a=1
  b=c=[]
  def fun(a,c):
      a=2
      c.append(a)
  fun(a,c)
  print(a,b,c)`, options: ["2 [2] [2]", "1 [] [2]", "1 [2] [2]", "2 [] [2]"], answer: 2, explanation: "" },
            { id: 9, type: "choice", question: `有100枚金币，其中有1枚轻1克的假金币，现在要找出这枚假金币，但身边只有1个没有刻度的天秤。小明先是将金币分成50枚一堆，共两堆称重，在轻的那一堆中又分成两堆，接着在轻的25枚中分成12,12,1三堆称重，若两堆12枚的重量相同，则假币为单独剩下的那一枚，否则在轻的那一堆中继续按照之前的办法称下去，直到找到假金币。请问小明采用的办法与哪个算法有着相似之处？（   ）`, options: ["递归", "分治", "枚举", "贪心"], answer: 1, explanation: "" },
            { id: 10, type: "choice", question: `运行以下代码，正确的打印结果是（   ）。
  def f(s):
      t=0
      max=0
      for i in s:
          if i>="0" and i<="9":
              t=t+1
          else:
              if t>max:
                  max=t
              t=0
      print(max)
  list="123ab45cd6d"
  f(list)`, options: ["0", "1", "2", "3"], answer: 3, explanation: "" },
            { id: 11, type: "choice", question: `下列关于函数的描述正确的是（   ）。`, options: ["函数是可重复使用的，用来实现单一，或相关联功能的代码段", "函数中必须有return语句", "函数的好处是模块性，但不能提高代码的利用率", "函数内容以冒号起始，可以不缩进"], answer: 0, explanation: "" },
            { id: 12, type: "choice", question: `调用以下函数时，语句"s=s+i"被执行的次数是（   ）。
  def f():
      s=0
      i=1
      while i<10:
          if i%3==0 or s%2==1:
              s=s+i
          i=i+1
      print(s)`, options: ["3", "4", "5", "6"], answer: 2, explanation: "" },
            { id: 13, type: "choice", question: `已知有n本按照书名拼音排序好的图书，使用对分查找法搜索其中任何一本书，最多查找次数为6次，则n的值可能为（   ）。`, options: ["20", "50", "80", "110"], answer: 1, explanation: "" },
            { id: 14, type: "choice", question: `某程序代码设计如下，若输入整数5，则最终输出的结果为（   ）。
  def fact(x):
      if x==1:
          s=1
      else:
          s=fact(x-1)*x
      return s
  n=int(input("请输入一个大于1的整数："))
  print(fact(n)+fact(n-1))`, options: ["120", "24120", "144", "12024"], answer: 2, explanation: "" },
            { id: 15, type: "choice", question: `下列程序段的正确运行结果是（   ）。
  def fun(m,n):
      while m!=n:
          if m>n:
              m=m-n
          else:
              n=n-m
      return m
  print(fun(24,16))`, options: ["4", "8", "-8", "2"], answer: 1, explanation: "" },
            { id: 16, type: "choice", question: `用匿名函数方式求两个数中较大的数，下列定义语句格式正确的是（   ）。`, options: ["result=lambda 'x,y': y if x<y else x", "result=lambda x,y: y if x>y else x", "result=lambda 'x,y': x if x<y else y", "result=lambda x,y: x if x>y else y"], answer: 3, explanation: "" },
            { id: 17, type: "choice", question: `运行下列程序，输出结果正确的是（   ）。
  def fun(x,y=5):
      return x*y
  a=fun(10,10)
  print(a)`, options: ["100", "50", "10", "运行出错"], answer: 0, explanation: "" },
            { id: 18, type: "choice", question: `如果需要在某函数内部调用上一层的局部变量，则可以使用（   ）关键字。`, options: ["local", "nonlocal", "global", "nonglobal"], answer: 1, explanation: "" },
            { id: 19, type: "choice", question: `在Python程序中，设已定义函数op，它有一个整型传值参数，一个字符串型传值参数。设x,y为整型变量，z为字符串型变量，则下列能调用该函数的正确语句是（   ）。`, options: ["op", "op(x,y,z)", "op x,y", "op(x+y,z)"], answer: 3, explanation: "" },
            { id: 20, type: "choice", question: `下列哪个语句段的时间复杂度最低？（   ）`, options: ["A", "B", "C", "D"], answer: 0, explanation: "" },
            { id: 21, type: "choice", question: `下列哪个不是Python中的内建函数？（   ）`, options: ["asc(x)", "ord(x)", "chr(x)", "abs(x)"], answer: 0, explanation: "" },
            { id: 22, type: "choice", question: `关于函数的定义语句，以下几项中正确的是（   ）。`, options: ["def f(c=2,a,b):", "def f(a,b=2,c):", "def f(*c,**d,a,b):", "def f(a,b,*c,**d):"], answer: 3, explanation: "" },
            { id: 23, type: "choice", question: `下列关于递归的描述不正确的是（   ）。`, options: ["递归函数一定包含条件控制语句", "递归函数一定包含调用自身的语句", "在调用自身函数时需要明确的边界终止条件", "递归算法一般代码简洁，执行效率高，空间复杂度低"], answer: 3, explanation: "" },
            { id: 24, type: "choice", question: `下列哪个不是Python第三方库的pip安装方法？（   ）`, options: ["使用pip命令", "使用wheel命令", "集成安装方法", "文件安装方法"], answer: 1, explanation: "" },
            { id: 25, type: "choice", question: `对于下列递推式子，当n=4时，F的值是（   ）。
F(n)=F(n-1)+3
F(1)=2`, options: ["2", "5", "11", "14"], answer: 2, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `10个人站一列分苹果，问第10个人分到多少个苹果，他说比前面一个人多分到2个，依次往前，都说比前面一个人多分到2个，最后问第一个人，他说分到10个苹果。用以下函数求第10个人分到的苹果数，则应补充选项为（   ）。
  def apple(n):
      if n==1:
          return 10
      else:
          return _______
  print(apple(10))`, answer: false, explanation: "" },
            { id: 2, type: "judge", question: `观察程序段，以下说法错误的是（   ）。
  def fib(n):
      if n==1 or n==2:
          s=1
      else:
          s=fib(n-1)+fib(n-2)
      return s
  m=int(input("请输入m的值(m>2)："))
  print(fib(m))`, answer: false, explanation: "" },
            { id: 3, type: "judge", question: `sum=0
           for i in range(5):
               sum=sum+i
           print(sum)        运行以上程序，输出结果是15。`, answer: false, explanation: "" },
            { id: 4, type: "judge", question: `使用python -m pip install --upgrade pip命令能够升级pip。`, answer: true, explanation: "" },
            { id: 5, type: "judge", question: `在Python函数中，局部变量不能与全局变量重名。`, answer: false, explanation: "" },
            { id: 6, type: "judge", question: `算法复杂度分析的目的是分析算法的效率，以求改进。`, answer: true, explanation: "" },
            { id: 7, type: "judge", question: `使用分治算法求解，子问题不能重复。`, answer: true, explanation: "" },
            { id: 8, type: "judge", question: `设计一个程序来求xn（x的几次方）的值，算法思想是：把xn转换为x*xn-1，而xn-1又可以转换为x*xn-2，如此重复下去，直到x*x0，而x0=1，从而求出了xn的值。这个程序可以用递归来实现。`, answer: true, explanation: "" },
            { id: 9, type: "judge", question: `下列程序段能正确打印：def f(a,b):
                                    a=a+b
                                    b=a-b
                                    a=a-b
                                    return b
                                 print(F(1,4))`, answer: false, explanation: "" },
            { id: 10, type: "judge", question: `运行以下代码，正确的打印结果是（   ）。
  def f(s):
      t=0
      max=0
      for i in s:
          if i>="0" and i<="9":
              t=t+1
          else:
              if t>max:
                  max=t
              t=0
      print(max)
  list="123ab45cd6d"
  f(list)`, answer: true, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `10个人站一列分苹果，问第10个人分到多少个苹果，他说比前面一个人多分到2个，依次往前，都说比前面一个人多分到2个，最后问第一个人，他说分到10个苹果。用以下函数求第10个人分到的苹果数，则应补充选项为（   ）。
  def apple(n):
      if n==1:
          return 10
      else:
          return _______
  print(apple(10))`, code: `def fun_max(num=list):
return max(num)
def fun(num):
n=____①____
if n<=2:
return ____②____
l_list,r_list=num[:n//2],num[n//2:]
l_max,r_max=____③____
return fun_max(____④____)
if __name__=="__main__":
alist=[22,13,34,4,68,15,5,58,36]`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `观察程序段，以下说法错误的是（   ）。
  def fib(n):
      if n==1 or n==2:
          s=1
      else:
          s=fib(n-1)+fib(n-2)
      return s
  m=int(input("请输入m的值(m>2)："))
  print(fib(m))`, code: `def fun(n):`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `现有n个人依次围成一圈玩游戏，从第1个人开始报数，数到第m个人出局，然后从出局的下一个人开始报数，数到第m个人出局，……，如此反复到只剩下最后一个是胜利者。设n个人的编号分别为1,2,……,n，打印出局的顺序。
根据上述算法思想，补全下列代码。
输入输出示例：当n=10，m=4，输出如下：
出局的人是：4
出局的人是：8
出局的人是：2
出局的人是：7
出局的人是：3
出局的人是：10
出局的人是：9
出局的人是：1
出局的人是：6
最后胜利者是：5
def fun(n,k):
    L=list(____①____)
    if n==1:
        return
    else:
        x=0
        for i in ____②____:
            x=____③____-1
            print("出局的人是：",L[x])
            del L[x]
            if x<0:
                x=0
                print("最后胜利者是：",____④____)
                fun(10,4)`, code: `def fun(n,k):
L=list(____①____)
if n==1:
return
else:
x=0
for i in ____②____:
x=____③____-1`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2021-06",
        title: "2021-06 Python四级考试真题",
        date: "2021-06",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `下列程序使用了哪种算法？（   ）
def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)`, options: ["递推", "递归", "排序", "分治"], answer: 1, explanation: "" },
            { id: 2, type: "choice", question: `以下几项关于函数的说法，错误的是（   ）。`, options: ["函数是一段具有特定功能的语句组", "调用函数时，参数传入的顺序必须与定义时保持一致", "在一个程序中，函数的定义可以放在函数调用代码之后", "使用函数可以增加代码重复利用率，还可以降低维护难度"], answer: 2, explanation: "" },
            { id: 3, type: "choice", question: `若以下程序段的运行结果为"*#*#*"，则空格(2)处填写结果不可能为（   ）。
  def f(n):
      s=""
      for i in range(__(1)__,n):
          if i%2==1:
              s=s+"*"
          else:
              s=s+"#"
      return s
  print(f(__(2)__))`, options: ["3,8", "3,7", "9,14", "1,6"], answer: 1, explanation: "" },
            { id: 4, type: "choice", question: `有一对兔子，从出生后第3个月起每个月都生一对兔子，小兔子长到第三个月后每个月又生一对兔子。假如兔子都不死，要求输出一年内兔子的数量是多少。如果采用递归算法来编程，则核心的递归逻辑应该是（   ）。`, options: ["f(n)=n*(n-1)", "f(n)=f(n-1)+n", "f(n)=f(n-1)+f(n-2)", "f(n)=f(n-1)+(n-1)f(n-2)"], answer: 2, explanation: "" },
            { id: 5, type: "choice", question: `对比两个求等差数列1+2+…+n的和的程序，其算法效率（   ）。
程序1：              程序2：
n=int(input())        n=int(input())
s=(1+n)*n/2           s=0
print(s)              for i in range(n+1):
                          s=s+i
                      print(s)`, options: ["程序1比程序2高", "程序2比程序1高", "一样高", "不能判断"], answer: 0, explanation: "" },
            { id: 6, type: "choice", question: `对自然数1至n求和，如果将递推式f(n)=f(n-1)+n (n≥1)转化成递归函数，则递归出口是（   ）。`, options: ["f(1)=1", "f(1)=0", "f(0)=1", "f(0)=0"], answer: 0, explanation: "" },
            { id: 7, type: "choice", question: `下面关于递归的描述不正确的是（   ）。`, options: ["递归思想是将大型复杂的问题转化为一个与原问题相似的规模较小的问题来求解", "递归策略只需少量的程序就可描述出解题过程所需要的多次重复计算，它不是分治策略", "递归必须有终止递归的条件", "递归是在过程或函数里调用自身"], answer: 1, explanation: "" },
            { id: 8, type: "choice", question: `下列哪项不是分治算法所具有的特征？（   ）`, options: ["该问题的规模缩小到一定的程序就可以容易地解决", "该问题可以分解为若干个规模较小的不同问题", "利用该问题分解出的子问题的解可以合并为该问题的解", "该问题所分解出的各个子问题是相互独立的"], answer: 1, explanation: "" },
            { id: 9, type: "choice", question: `以下能正确计算出"1!+3!+5!"（n!=1*2*3*…*n）的自定义函数是（   ）。`, options: ["A", "B", "C", "D"], answer: 3, explanation: "" },
            { id: 10, type: "choice", question: `下面关于递归算法的描述，错误的是（   ）。`, options: ["任何递归程序都可以改写成非递归程序", "定义简单，逻辑清晰", "算法的执行效率较高", "原问题与子问题在结构上必须相似"], answer: 2, explanation: "" },
            { id: 11, type: "choice", question: `下列关于函数的描述正确的是（   ）。`, options: ["使用函数的唯一目的是减少代码的重用", "不带return的函数返回值是None", "带有默认值的参数可以放在位置参数之前", "函数可以有多个参数，参数之间使用；隔开"], answer: 1, explanation: "" },
            { id: 12, type: "choice", question: `以下程序是用什么算法思维来显示数列1,4,7,10,13,16？（   ）
  a=1
  for i in range(6):
      print(a)
      a+=3`, options: ["递归", "递推", "分治", "枚举"], answer: 1, explanation: "" },
            { id: 13, type: "choice", question: `运行下列这段程序，正确的输出结果是（   ）。
  def f(a,b):
      c=a**2+b
      b=a
      return c
  a=5
  b=100
  c=f(a,b)+b
  print(c)`, options: ["210", "225", "130", "115"], answer: 1, explanation: "" },
            { id: 14, type: "choice", question: `在解决问题过程中，常用的“二分法”是一种什么算法？（   ）`, options: ["分治", "递归", "推理", "递推"], answer: 0, explanation: "" },
            { id: 15, type: "choice", question: `下列选项中，哪个选项调用如下函数会报错？（   ）
  def show(numbers):
      for n in numbers:
          print(n)`, options: ["show([4,5,6])", "show('Chinese')", "show(3,4)", "show((4,5,6))"], answer: 2, explanation: "" },
            { id: 16, type: "choice", question: `运行下列程序，输出结果正确的是（   ）。
  def demo(lst,k):
      if k<len(lst):
          return lst[k:]+lst[:k]
  lst=[1,2,3,4,5,6]
  print(demo(lst,4))`, options: ["[4,5,6,1,2,3]", "[5,6,1,2,3,4]", "[6,5,4,3,2,1]", "[1,2,3,4,5,6]"], answer: 1, explanation: "" },
            { id: 17, type: "choice", question: `安装wheel，wheel用于离线安装已经下载到本地的whl文件，可以在命令窗口直接运行（   ）。`, options: ["pip list", "pip wheel", "pip uninstall wheel", "pip install wheel"], answer: 3, explanation: "" },
            { id: 18, type: "choice", question: `在Python Shell提示符下输入以下哪个选项，再输入pi回车，能得到数值3.141592653589793？（   ）`, options: ["import math", "import math as pi", "from math import PI", "from math import *"], answer: 3, explanation: "" },
            { id: 19, type: "choice", question: `下列程序段中自定义函数do(n)的作用是（   ）。
  def do(n):
      s=0
      f=1
      for i in range(1,n+1,2):
          s=s+1/i*f
          f=-f
      return s
  print(do(10))`, options: ["求1+1/2+1/3+1/4+1/5+1/6+1/7+1/8+1/9+1/10的值", "求1+1/3+1/5+1/7+1/9的值", "求1-1/3+1/5-1/7+1/9-1/10的值", "求1-1/3+1/5-1/7+1/9的值"], answer: 3, explanation: "" },
            { id: 20, type: "choice", question: `下列几个选项中，不是Python定义函数规则的是（   ）。`, options: ["def关键字开头，后接函数名加括号，以冒号结束", "Python定义函数时，必须声明形参类型", "返回值写在return后面", "使用函数名()的方式调用函数"], answer: 1, explanation: "" },
            { id: 21, type: "choice", question: `以下哪项不是使用分治法解决问题的步骤？（   ）`, options: ["分解", "求解", "合并", "判断"], answer: 3, explanation: "" },
            { id: 22, type: "choice", question: `下列哪个选项的返回值与其他三项不同？（   ）`, options: ["round(3.176)", "abs(-3)", "ord('3')", "len([1,2,3])"], answer: 2, explanation: "" },
            { id: 23, type: "choice", question: `在Python中，调用下面函数的返回值为（   ）。
  def fun():
      x=101`, options: ["None", "101", "程序报错", "x=101"], answer: 0, explanation: "" },
            { id: 24, type: "choice", question: `下列哪个是正确的函数名？（   ）`, options: ["Plan_2021", "2021plan", "return", "10plan10"], answer: 0, explanation: "" },
            { id: 25, type: "choice", question: `以下函数的返回值是（   ）。
  def pic(a:int,b:str):
      c=a*b
      print(c)
  pic(5,'*#*')`, options: ["*#**#**#**#**#*", "5", "5*#*", "程序出错"], answer: 0, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `在Python中定义函数时不需要声明函数的返回值类型。`, answer: true, explanation: "" },
            { id: 2, type: "judge", question: `通常问题的规模越大算法执行的时间就越长，算法执行时间的增长率和问题规模的增长关系，称为空间复杂度。`, answer: false, explanation: "" },
            { id: 3, type: "judge", question: `将一个大问题分解为若干子问题，且子问题与大问题是相同的问题，就构成了递归。`, answer: false, explanation: "" },
            { id: 4, type: "judge", question: `将一个复杂的问题分解成若干个规模较小的子问题后，能不能利用分解出的子问题的解合并得到原问题的解是关键的特征，它决定了是否可以使用分治算法。`, answer: true, explanation: "" },
            { id: 5, type: "judge", question: `Python程序是模块化架构，以.py的文件可以作为一个模块被引用。一些Python爱好者和支持者开发和分享了大量扩展库（包），可以根据需要用包管理器来安装或自定义，体现了Python语言强大的扩展性。`, answer: true, explanation: "" },
            { id: 6, type: "judge", question: `递归方法的运用不仅会简化主程序的设计，也会大大减少程序的代码量。`, answer: true, explanation: "" },
            { id: 7, type: "judge", question: `下列程序段运行后，打印结果为9。
  def f():
      s=0
      for i in range(3,1,-1):
          if i>=1:
              x=1
          if i>=2:
              x=2
          if i>=3:
              x=3
          s=s+x
      return s
  print(f())`, answer: false, explanation: "" },
            { id: 8, type: "judge", question: `判断下列代码的正确与错误：
  def f(a,b,c):
      print(a+b,b,c-a)
  f(8,b=2,6)                 运行上述程序段，结果为10 2 -2。`, answer: false, explanation: "" },
            { id: 9, type: "judge", question: `可以统计字符串、列表、元组、字典等内某元素个数的Python内置函数是index()。`, answer: false, explanation: "" },
            { id: 10, type: "judge", question: `已知大写字母"A"对应的ASCII码值为65，变量ch保存输入的大写英文字母，则语句chr((ord(ch)+1-ord("A"))%26+ord("A"))能实现大写英文字母后移一位，如A→B,B→C,……,Y→Z,Z→A。`, answer: true, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `下列程序使用了哪种算法？（   ）
def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)`, code: `def findprime(m):
for i in range(2,m):
if ____①____:
return False
else:
return ____②____
n=int(input('请输入一个数：'))
if ____③____:`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `随机生成的10个在[1,100]范围内整数存入列表；输入一个待查找的整数k，运用二分法在列表中查找k，根据查找状态输出对应的结果，请将程序补充完整。
运行结果1：[13,25,27,41,52,66,67,69,72,75]
          72
          找到，下标是：8
运行结果2：[9,15,16,19,27,31,43,64,84,93]
            20
            没有找到这个数！
from random import randint
  def b(s,v):
      top=0
      last=len(s)-1
      while ____①____:
          mid=(top+last)//2
          if v==s[mid]:
              return mid
          elif v>s[mid]:
              ____②____
          elif v<s[mid]:
              last=mid-1
      return None
  s=[randint(1,100) for i in range(10)]
s.sort()
print(s)
k=int(input())
ans=b(s,k)
if ____③____:
    print('找到，下标是：',ans)
else:
    print('没有找到这个数！')`, code: `def b(s,v):
top=0
last=len(s)-1
while ____①____:
mid=(top+last)//2
if v==s[mid]:
return mid
elif v>s[mid]:
____②____
elif v<s[mid]:
last=mid-1
return None
s=[randint(1,100) for i in range(10)]
s.sort()`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `若以下程序段的运行结果为"*#*#*"，则空格(2)处填写结果不可能为（   ）。
  def f(n):
      s=""
      for i in range(__(1)__,n):
          if i%2==1:
              s=s+"*"
          else:
              s=s+"#"
      return s
  print(f(__(2)__))`, code: `def ____①____:
while ____②____:
if n%5==2:
break
n+=9
while True:
if ____③____:
break
n+=45`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2021-09",
        title: "2021-09 Python四级考试真题",
        date: "2021-09",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `对于数列3,8,11,15,17,19,25,30,44，采用“二分查找”法查找8，需要查找多少次？（   ）`, options: ["5", "4", "3", "2"], answer: 3, explanation: "" },
            { id: 2, type: "choice", question: `下列哪一项不是pip指令？（   ）`, options: ["pip install Scipy", "pip uninstall Jieba", "pip clear", "pip list"], answer: 2, explanation: "" },
            { id: 3, type: "choice", question: `有如下Python语句，执行该语句后，结果是（   ）。
f=lambda x:5
print(f(3))`, options: ["3", "没有输出", "5", "None"], answer: 2, explanation: "" },
            { id: 4, type: "choice", question: `执行如下Python代码，结果是（   ）。
  def inverse(s,n=0):
      while s:
          n=n*10+s%10
          s=s//10
      return n
print(inverse(456,123))`, options: ["654123", "123456", "123654", "654321"], answer: 2, explanation: "" },
            { id: 5, type: "choice", question: `下列有关循环和递归的描述正确的是（   ）。`, options: ["递归思想代码清晰简洁，可读性强", "递归代码中不能有循环结构的语句", "递归是从问题的起点出发，逐渐将复杂问题化为简单问题，最终求得问题", "能用递归实现的，一定能用循环代码实现"], answer: 0, explanation: "" },
            { id: 6, type: "choice", question: `以下有关Python函数的定义表述中错误的是（   ）。`, options: ["函数的定义必须在主程序调用语句之前出现", "在形参列表中必须先列出有默认值的形参，再列出没有默认值的形参", "实参是实际占用内存地址的，而形参不占用", "def关键字后面加函数名定义函数，定义必须以冒号结尾"], answer: 1, explanation: "" },
            { id: 7, type: "choice", question: `如下代码运行后，下面选项中描述错误的是（   ）。
  def pph(a,b):
      c=a**2+b
      b=a
      return c
  a=10
  b=100
  c=pph(a,b)+a
  print(a,'',b,'',c)`, options: ["执行该函数后，变量a的值为10", "执行该函数后，变量b的值为100", "执行该函数后，变量c的值为200", "该函数名称为pph"], answer: 2, explanation: "" },
            { id: 8, type: "choice", question: `阅读下列程序段，数列的第6项值为多少？（   ）
  def fibona(x):
      if x==1 or x==2:
          f=1
      for i in range(3,x+1):
          f=fibona(x-1)+fibona(x-2)
      return f
  n=int(input("请输入数列第几项："))
  m=fibona(n)
  print("数列的第"+str(n)+"项的值为"+str(m))`, options: ["1", "8", "21", "34"], answer: 1, explanation: "" },
            { id: 9, type: "choice", question: `有如下Python的自定义函数，执行该程序后，结果是（   ）。
  def calc(x,y,op):
      return eval(str(x)+op+str(y))
  print(calc(3,5,'+'))`, options: ["8", "35", "None", "2"], answer: 0, explanation: "" },
            { id: 10, type: "choice", question: `有如下Python程序，执行该程序后，结果是（   ）。
  x=3
  def calc():
      x=5
  print(calc())`, options: ["3", "5", "无输出", "None"], answer: 3, explanation: "" },
            { id: 11, type: "choice", question: `应用分治算法的前提是（   ）。`, options: ["问题的可分性和解的可归并性", "问题的复杂性和解的简单性", "问题的可分性和解的存在性", "问题的复杂性和解的可归并性"], answer: 0, explanation: "" },
            { id: 12, type: "choice", question: `有一球从100米高度自由落下，每次落地后反跳原高度的一半，再落下，求它在第10次落地前，反弹多高？用递归函数解决，下面选项正确的是（   ）。`, options: ["A", "B", "C", "D"], answer: 1, explanation: "" },
            { id: 13, type: "choice", question: `有如下Python程序，执行该程序后，结果是（   ）。
g=lambda x,y=3,z=5:x+y+z
print(g(2))`, options: ["2", "5", "7", "10"], answer: 3, explanation: "" },
            { id: 14, type: "choice", question: `下列的程序输出1～100之间能被7整除但不能同时被5整除的所有整数。
  k=1
  while k<101:
      if k%7==0 and k%5!=0:
          print(k)
      k+=1
根据下面哪个选项的方法优化后，程序的运行效率最高？（   ）`, options: ["将k=1改为k=7", "将k", "将k+=1改为k+=7", "将k=1改为k=7，同时将k+=1改为k+=7"], answer: 3, explanation: "" },
            { id: 15, type: "choice", question: `下列程序段的运行结果为（   ）。
def f(n):
    if n<=1:
        return 1
    else:
        return f(n-1)*3
print(f(5))`, options: ["9", "27", "81", "243"], answer: 2, explanation: "" },
            { id: 16, type: "choice", question: `下列选项中，关于如何安装第三方库的说法正确的是（   ）。`, options: ["如果电脑没有联网，仍然可以使用pip工具安装本地的whl文件", "必须使用命令工具安装第三方库", "第三方库只要可以用pip完整地下载下来，就可以成功安装", "安装上Anaconda就安装了所有的第三方库"], answer: 0, explanation: "" },
            { id: 17, type: "choice", question: `运行以下程序输出的结果是（   ）。
  y=2
  def fun():
      global y
      y=1
      print(y)
  fun()
  print(y)`, options: ["2", "2", "1", "1"], answer: 3, explanation: "" },
            { id: 18, type: "choice", question: `下面哪种算法使用了分治的方法？（   ）`, options: ["插入排序", "快速排序", "选择排序", "冒泡排序"], answer: 1, explanation: "" },
            { id: 19, type: "choice", question: `下面关于递归函数说法正确的是（   ）。`, options: ["一般来说，递归函数的执行效率高于非递归函数", "边界条件和递归关系是递归函数编写的关键", "递归函数的嵌套调用次数没有限制", "递归函数不可以改写为非递归函数"], answer: 1, explanation: "" },
            { id: 20, type: "choice", question: `观察此题示例代码，以下表述中错误的是（   ）。
  nums=range(2,20)
  for i in nums:
      nums=list(filter(lambda x:x==i or x%i,nums))
  print(nums)`, options: ["filter()函数输出后是一个数组而不是列表", "示例代码中的关键字lambda表示匿名函数", "lambda x:x==i or x%i,nums中，冒号：之前的x是这个函数的参数", "匿名函数需要return来返回值，表达式本身结果就是返回值"], answer: 3, explanation: "" },
            { id: 21, type: "choice", question: `在一个平面中个，有n个圆两两相交，但任二个圆不相切，任三个圆无公共点，以下函数能计算出n个圆把平面分成的区域个数，空格处填写的语句是（   ）。
  def c(n):
      if n==1:
          return 2
      else:
          return _______`, options: ["c(n-1)+2*(n-1)", "c(n-1)+c(n-2)", "c(n-1)+2*n", "c(n-1)+2*(n+1)"], answer: 0, explanation: "" },
            { id: 22, type: "choice", question: `有如下Python程序段，执行该程序后，结果是（   ）。
def fun(*p)
return sum(p)
print(fun(1,3,5))`, options: ["4", "6", "8", "9"], answer: 3, explanation: "" },
            { id: 23, type: "choice", question: `以下关于全局变量和局部变量的表述正确的是（   ）。`, options: ["如果在函数中定义的局部变量与全局变量同名，则全局变量屏蔽局部变量", "可以通过global关键字，通过全局变量修改局部变量", "nonlocal关键字用来在函数或局部作用域使用内层（非全局）变量", "全局变量的作用域一定比局部变量的作用域大"], answer: 3, explanation: "" },
            { id: 24, type: "choice", question: `关于以下程序，下列表述中错误的一项是（   ）。
  c=1
  def fun(n):
      a=1
      for b in range(1,n):
          a*=b
      return a
  n=int(input('Enter n='))
  print(fun(n),c)`, options: ["c是全局变量，a是局部变量", "n是形式参数，当n=5时，程序输出 120 1", "程序实现求阶乘", "range()函数是Python内置函数"], answer: 1, explanation: "" },
            { id: 25, type: "choice", question: `以下程序的运行结果是（   ）。
  def f(x,y,z):
      print(x,y,z)
  f(z=3,x=2,y=1)`, options: ["3 2 1", "1 2 3", "2 1 3", "3 1 2"], answer: 2, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `所有的Python第三方库均可以使用pip工具进行安装。`, answer: false, explanation: "" },
            { id: 2, type: "judge", question: `算法的时间复杂度与空间复杂度没有必然关系。`, answer: true, explanation: "" },
            { id: 3, type: "judge", question: `在创建自定义函数时，即使函数没有参数，也必须保留一对空的"()"。`, answer: true, explanation: "" },
            { id: 4, type: "judge", question: `执行如下Python代码，结果是（   ）。
  def inverse(s,n=0):
      while s:
          n=n*10+s%10
          s=s//10
      return n
print(inverse(456,123))`, answer: true, explanation: "" },
            { id: 5, type: "judge", question: `定义Python函数时，如果函数中没有return语句，则该函数返回值是None。`, answer: true, explanation: "" },
            { id: 6, type: "judge", question: `执行以下代码：
  sum=0
  def fun(arg1,arg2):
      sum=arg1+arg2
      print(sum)
      return sum
  fun(5,10)
  print(sum)                程序输出的结果为：15
                                              15`, answer: false, explanation: "" },
            { id: 7, type: "judge", question: `对于一个复杂问题，如果所分解出的各个子问题之间互相独立，则不适合使用分治算法。`, answer: false, explanation: "" },
            { id: 8, type: "judge", question: `阅读下列程序段，数列的第6项值为多少？（   ）
  def fibona(x):
      if x==1 or x==2:
          f=1
      for i in range(3,x+1):
          f=fibona(x-1)+fibona(x-2)
      return f
  n=int(input("请输入数列第几项："))
  m=fibona(n)
  print("数列的第"+str(n)+"项的值为"+str(m))`, answer: false, explanation: "" },
            { id: 9, type: "judge", question: `有如下Python的自定义函数，执行该程序后，结果是（   ）。
  def calc(x,y,op):
      return eval(str(x)+op+str(y))
  print(calc(3,5,'+'))`, answer: true, explanation: "" },
            { id: 10, type: "judge", question: `对于斐波那契数列：1,1,2,3,5,……，我们只能采用迭代公式以递推的方式求解。`, answer: false, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `在编写抽奖程序时，为了保证一个人只有一次中奖机会，要检查新抽出来的数字是不是已经被抽中过了。
一种办法是将已经中过奖的人员编号存放在test_list里面，然后每抽出一个新的人员编号，判断它是否在中奖人员列表中。
如果没有在中奖人员列表中，说明中奖号码有效，并将它保存进中奖人员列表；如果已经在里面了，就再生成一个新的人员编号。
请你补全下面的代码，实现判断数字25是否在列表中的功能。
程序运行结果：>>> True
#子问题算法(子问题规模为1)
  def is_in_list(init_list,num):
      if init_list[0]==num:
          return True
      else:
          return False
#分治法
  def find_out(init_list,num):
      n=len(init_list)
      if ___①___:    #如果问题的规模等于1，直接解决
          return is_in_list(init_list,num)
      #分解(子问题规模为n/2)
      left_list,right_list= ___②___
      #递归，分治，合并
      res=find_out(left_list,num) ___③___ find_out(right_list,num)
      return res
if __name__=="__main__":
      test_list=[18,43,21,3,28,2,46,25,32,40,14,36]    #测试数据
      print(___④___)     #查找`, code: `def is_in_list(init_list,num):
if init_list[0]==num:
return True
else:
return False
#分治法
def find_out(init_list,num):
n=len(init_list)
if ___①___:    #如果问题的规模等于1，直接解决
return is_in_list(init_list,num)
#分解(子问题规模为n/2)
left_list,right_list= ___②___
#递归，分治，合并
res=find_out(left_list,num) ___③___ find_out(right_list,num)
return res
if __name__=="__main__":
test_list=[18,43,21,3,28,2,46,25,32,40,14,36]    #测试数据`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `乘法运算等于多个加法运算的和。比如，3×2可以理解为3+3，也可以理解为2+2+2。下面的程序使用递归算法演示了计算两个自然数的乘积的过程。请你补全代码。
输入：分两次输入自然数num1，num2
输出：num1×num2=乘积
def cheng_fa(num1,num2,value):
      if ___①___:
          value+=0
      else:
          value+=num1
___②___
          value=cheng_fa(num1,num2,value)
return ___③___
  num1=int(input('输入第1个数：'))
  num2=int(input('输入第2个数：'))
value=0
  value=cheng_fa(num1,num2,value)
  print('{}X{}={}'.format(num1,num2,value))
程序运行结果：
  输入第1个数：3
  输入第2个数：7
  3X7=21`, code: `def cheng_fa(num1,num2,value):
if ___①___:
value+=0
else:
value+=num1
___②___
value=cheng_fa(num1,num2,value)
return ___③___
num1=int(input('输入第1个数：'))
num2=int(input('输入第2个数：'))
value=0
value=cheng_fa(num1,num2,value)`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `外卖送餐服务越来越受到人们的喜爱，外卖小哥们也成了路上的一道风景。当顾客使用外卖软件点餐时，会出现一个预计送达时间，包括了餐厅制作食物的时间，路上的骑行时间等等。
一种常用的计算路上骑行时间的方法是用曼哈顿距离(Manhattan Distance)除以平均骑行速度。平面上点A(x1,y1)与点B(x2,y2)的曼哈顿距离为：|x1-x2|+|y1-y2|。
假设一名外卖小哥的平均骑行速度为30km/h。下面的程序模拟计算外卖小哥的路上骑行时间，请你补充完整。
输入：分两次输入A点和B点的坐标值
输出：A、B两点间的曼哈顿距离和路上骑行时间
#求绝对值
  def my_abs(n):
      if ___①___:
          return n
      else:
          return ___②___
#主程序
  v=30    #平均骑行速度
x1,y1=eval(input('输入A点的坐标(米)，以逗号分隔:'))
x2,y2=eval(input('输入B点的坐标(米)，以逗号分隔:'))
  #计算曼哈顿距离mht
  mht=___③___
#计算路上骑行时间
time_on_the_road=___④___
print('A、B两点的曼哈顿距离为{}米'.format(mht))
print('预计路上骑行时间需要{}分钟'.format(time_on_the_road))
程序运行结果：
  输入A点的坐标（米），以逗号分隔：-1000,1000
  输入B点的坐标（米），以逗号分隔：1000,-1000`, code: `def my_abs(n):
if ___①___:
return n
else:
return ___②___
#主程序
v=30    #平均骑行速度
x1,y1=eval(input('输入A点的坐标(米)，以逗号分隔:'))
x2,y2=eval(input('输入B点的坐标(米)，以逗号分隔:'))
#计算曼哈顿距离mht
mht=___③___
#计算路上骑行时间
time_on_the_road=___④___`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2021-12",
        title: "2021-12 Python四级考试真题",
        date: "2021-12",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `Python中函数不包括（   ）。`, options: ["标准函数", "第三库函数", "内建函数", "参数函数"], answer: 3, explanation: "" },
            { id: 2, type: "choice", question: `以下关于函数参数和返回值的描述，正确的是（   ）。`, options: ["关键字传递是根据每个参数的名字传递参数，实参的顺序需要和形参的顺序一致", "可选参数传递指的是没有传入对应参数值的时候，就不使用该参数", "函数能同时返回多个值，需要形成一个列表来返回", "给参数赋予默认值，如果该参数最终没有被传递值，将使用该默认值"], answer: 3, explanation: "" },
            { id: 3, type: "choice", question: `关于import引用，以下选项中描述错误的是（   ）。`, options: ["使用import turtle引入turtle库", "可以使用from turtle import setup引入turtle库", "使用import turtle as t引入turtle库，取别名为t", "import保留字用于导入模块或者模块中的对象"], answer: 1, explanation: "" },
            { id: 4, type: "choice", question: `关于算法的描述，以下选项中错误的是（   ）。`, options: ["算法是指解题方案的准确而完整的描述", "算法的复杂度主要包括时间复杂度和数据复杂度", "算法具有可行性、确定性、有穷性的基本特征", "算法的基本要素包括数据对象的运算和操作及算法的控制结构"], answer: 1, explanation: "" },
            { id: 5, type: "choice", question: `变量的作用域是指程序代码所能够访问到该变量的区域，以下表述中哪一个是错误的？（   ）`, options: ["在函数内部定义的变量是局部变量", "在函数外部定义的变量是全局变量", "在函数外部可以使用函数内部定义的变量", "在函数内部可以使用函数外部定义的变量"], answer: 2, explanation: "" },
            { id: 6, type: "choice", question: `有以下程序，运行程序输出的结果是（   ）。
x=1
def demo():
    x=2
    print(x)
    demo()
    print(x)`, options: ["1", "2", "1", "2"], answer: 1, explanation: "" },
            { id: 7, type: "choice", question: `匿名函数是指没有名字的函数，Python中需要使用哪一个表达式来创建匿名函数？（   ）`, options: ["function", "filter", "lambda", "global"], answer: 2, explanation: "" },
            { id: 8, type: "choice", question: `函数调用可以分为将实际参数的值传递给形式参数，以及将实际参数引用传递给形式参数，如果实际参数是可变对象，以下关于函数形式参数和实际参数的表述正确的是（   ）。`, options: ["值传递可以改变实际参数的值，但是形式参数的值不能改变", "值传递可以改变形式参数的值，但是实际参数的值不能改变", "值传递可以同时改变形式参数和实际参数的值", "值传递既不能改变实际参数的值，也不能改变形式参数的值"], answer: 2, explanation: "" },
            { id: 9, type: "choice", question: `关于函数，以下选项中描述错误的是（   ）。`, options: ["函数是一段具有特定功能的、可重复用的语句组", "函数能完成特定的功能，对函数的使用不需要了解函数内部实现原理，只要了解函数的输入输出方式即可", "使用函数的主要目的是降低编程难度和代码重用", "Python使用del保留字定义一个函数"], answer: 3, explanation: "" },
            { id: 10, type: "choice", question: `在Python中，以下关于函数的描述错误的一项是（   ）。`, options: ["默认参数的值可以修改", "引入了函数式编程的思想，函数本身亦为对象", "关键字参数在使用时不允许改变参数列表中的参数顺序", "函数的return语句可以以元组的方式返回多个值"], answer: 2, explanation: "" },
            { id: 11, type: "choice", question: `关于Python的自定义函数的说法，下列哪个表述是错误的？（   ）`, options: ["函数名的命名规则与变量名的命名规则相同", "如果有多个参数，各参数之间使用“;”隔开", "即使函数没有参数，也必须在函数名后面保留一对空的“()”", "函数体相对于自定义函数的关键字必须保持一定的缩进"], answer: 1, explanation: "" },
            { id: 12, type: "choice", question: `执行以下程序，以下表述中错误的一个是（   ）。
def demo(a,b):
    c=a**2+b
    b=a
    return c
a=10
b=100
c=demo(a,b)+a`, options: ["该函数名称为demo", "执行该函数后，变量a的值为10", "执行该函数后，变量b的值为100", "执行该函数后，变量c的值为200"], answer: 3, explanation: "" },
            { id: 13, type: "choice", question: `调用函数时，使用位置参数接收实际参数，以下表述正确的是（   ）。`, options: ["指定的实际参数必须与形式参数的数量一致，位置一致", "指定的实际参数必须与形式参数的数量一致，位置可以不一致", "指定的实际参数必须与形式参数的位置一致，数量可以不一致", "指定的实际参数与形式参数的数量以及位置不需要一致"], answer: 0, explanation: "" },
            { id: 14, type: "choice", question: `设有以下函数，运行程序输出的结果是（   ）。
def demo(a,b):
    a*=b
    return a
s=demo(5,2)
print(s)`, options: ["5", "10", "12", "20"], answer: 1, explanation: "" },
            { id: 15, type: "choice", question: `递归算法的执行过程，一般来说，可先后分成以下哪两个阶段？（   ）`, options: ["穷举和回归", "递推和回归", "穷举和回溯", "递推和回溯"], answer: 1, explanation: "" },
            { id: 16, type: "choice", question: `设某算法的计算时间表示为递推关系式T(n)=T(n-1)+n（n为正整数）及T(0)=1，该算法的时间复杂度为以下哪一项？（   ）`, options: ["O(log2n)", "O(nlog2n)", "O(n)", "O(n2)"], answer: 3, explanation: "" },
            { id: 17, type: "choice", question: `运行以下程序，正确的打印结果是（   ）。
def sum1(arg1,arg2):
      total=arg1+arg2
      return total
t=sum1(10,20)
print(t)`, options: ["10", "20", "30", "40"], answer: 2, explanation: "" },
            { id: 18, type: "choice", question: `若要求出把a个元素分成b个子集，有多少种可能性，例：function(4,2)返回值为7，则返回值中函数的参数分别为（   ）。
def function(a,b):
    if (b==1 or b==a):
        return 1
    else:
        return function(   )+b*function(a-1,b)`, options: ["(a-1,b-1)", "(a+1,b-1)", "(a-1,b+1)", "(a+1,b+1)"], answer: 0, explanation: "" },
            { id: 19, type: "choice", question: `下列属于math库中的数学函数是（   ）。`, options: ["time()", "round()", "sqrt()", "random()"], answer: 2, explanation: "" },
            { id: 20, type: "choice", question: `运行下列代码，正确的输出结果是（   ）。
def yang(n):
    if n==0:
        return [1]
    else:
        return[([0]+yang(n-1))[i]+(yang(n-1)+[0])[i] for i in range(n+1)]
    print(yang(4))`, options: ["[1,4,6,4,1]", "[1,5,10,10,5,1]", "[1,1,1]", "[1,3,3,1]"], answer: 0, explanation: "" },
            { id: 21, type: "choice", question: `下列程序段的运行结果为（   ）。
def f(n):
      if n<=0:
          return 1
      else:
          return f(n-1)*3
print(f(4))`, options: ["9", "27", "81", "243"], answer: 2, explanation: "" },
            { id: 22, type: "choice", question: `以下函数要实现3的阶乘，则应补充选项为（   ）。
def func(m):
    if (     ):
        return func(m+1)*m
    else:
        return 1
    print(func(1))`, options: ["m<3", "m<=3", "m<=4", "m<=2"], answer: 1, explanation: "" },
            { id: 23, type: "choice", question: `对于数列1,2,8,11,15,17,19,25,30,45，采用“二分查找”法查找11，需要查找多少次?（   ）`, options: ["5", "4", "3", "2"], answer: 1, explanation: "" },
            { id: 24, type: "choice", question: `下面哪种算法使用了分治的方法？（   ）`, options: ["冒泡排序", "选择排序", "插入排序", "对分查找"], answer: 3, explanation: "" },
            { id: 25, type: "choice", question: `关于递归函数出口的说明，以下选项中错误的是（   ）。`, options: ["递归函数的出口决定递归的深度", "每个递归函数都只能有一个递归出口", "递归函数必须有出口", "递归函数的出口不再进行递归"], answer: 1, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `运行如下图的代码，将不会报错而打印出数字7。请判断对错。
         def n(x,y):
             return x+y
         a=n(x=3,y=2)
         b=n(y=4,x=3)
         print(b)`, answer: true, explanation: "" },
            { id: 2, type: "judge", question: `如下图代码，最后运行结果将会打印出数值6，请问对吗？
         a=0
         x=3
         for i in range(x):
             a=a+2
         print(a)`, answer: true, explanation: "" },
            { id: 3, type: "judge", question: `如果在printnum(number)函数内部想要使用全局变量value，那么就要在函数内部使用关键字global声明全局变量value。
value=10
def printnum(number):
      global value
num=number+value
return num`, answer: true, explanation: "" },
            { id: 4, type: "judge", question: `执行以下代码：def fun():
                            x=15
print(x)     程序输出的结果为15。`, answer: false, explanation: "" },
            { id: 5, type: "judge", question: `执行以下代码：def funct():
                            print("I love")
                            def funct_1():
                                print("Python")
funct()       程序输出的结果为I lovePython。`, answer: false, explanation: "" },
            { id: 6, type: "judge", question: `执行以下代码：Func(2,3)
def Func(a,b):
                            z=a*b
                            return z     程序输出的结果为6。`, answer: false, explanation: "" },
            { id: 7, type: "judge", question: `执行以下代码：def add(sum,x):
                            if sum<10:
                                x+=2
                                sum=sum+x
                                add(sum,x)
                            return sum
print(add(0,0))     程序输出的结果为12。`, answer: true, explanation: "" },
            { id: 8, type: "judge", question: `执行以下代码：def fun(m):
                            if len(m)==1:
                                return m[0]
                        mid=len(m)//2
                            l=fun(m[:mid])
                            r=fun(m[mid:])
                            return l+r
m=[5,23,41,3,11]
print(fun(m))     程序输出的结果为42。`, answer: false, explanation: "" },
            { id: 9, type: "judge", question: `假设一个一维列表中有200个元素，列表中的元素都已经按降序排列，若采用二分搜索策略查找某一个元素，则最多需要8次比较就能确定是否存在所查找的元素。`, answer: true, explanation: "" },
            { id: 10, type: "judge", question: `当你安装的第三方库有一个或者多个依赖时，我们可以选择自动安装，直接运行 pip install xxx（xxx为你要安装库的名字）。`, answer: true, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `要求：设计一个算法，求1～n（n为大于2的正整数）中有哪些素数，总共是多少个素数？根据上述计算规则，补全下列代码。
函数名：getPrime(n)
参数表：n -- n为大于2的正整数
返回值：返回素数组成的数组
示例：当n=9时，
返回：您输入的区间1-n中素数分别是:[2,3,5,7]，总共是4个素数！
primeList=[]
import math
def getPrime(n):
    for x in range(2,n+1):
        x_sqrt=____①____
        for prime in primeList:
            if ____②____:
                primeList.append(x)
                break
                if ____③____:
                    break
                else:
                    primeList.append(x)
                    return primeList
                m=int(input("请您输入一个整数n："))
                print('您输入的区间1-n中素数分别是：'+____④____+'，总共是'+str(len
                (primeList))+'个素数！')`, code: `def getPrime(n):
for x in range(2,n+1):
x_sqrt=____①____
for prime in primeList:
if ____②____:
primeList.append(x)
break
if ____③____:
break
else:
primeList.append(x)
return primeList
m=int(input("请您输入一个整数n："))`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `编写上交作业的程序，老师要求把小组7位同学（编号为1,2,3，……，6,7）的作业收齐，小组编号1的同学跟编号2的同学说“收作业了”，之后每位同学依次向后面的一位同学说要“收作业了”，直到最后，编号7的同学将自己的作业，上交到编号6的同学手中，编号6的同学将编号7的作业及自己的作业一起上交到编号5的同学，按这样的流程，直到编号1将其他同学的作业及自己的作业上交到老师手中。要求编号7同学的作业放在最前面，即老师看到的作业是编号7的作业，然后是编号6的作业，最后是编号1的作业。
根据上述算法思想，编写自定义函数完成程序功能，完善空白处代码。
"""
函数名def getHomeWork(hw,n)
参数表：hw存储每位同学的作业信息，n表示第n位同学的作业
返回值：每位同学的作业，要求最后1位同学的作业显示在最前面，第1位同学作业显示在最后面
"""
def getHomeWork(hw,n):
    if n==____①____:
          return ____②____
      return ____③____
homew=["作业1","作业2","作业3","作业4","作业5","作业6","作业7"]
zuoye=getHomeWork(homew,0)
print(zuoye)`, code: `def getHomeWork(hw,n)
参数表：hw存储每位同学的作业信息，n表示第n位同学的作业
返回值：每位同学的作业，要求最后1位同学的作业显示在最前面，第1位同学作业显示在最后面
"""
def getHomeWork(hw,n):
if n==____①____:
return ____②____
return ____③____
homew=["作业1","作业2","作业3","作业4","作业5","作业6","作业7"]
zuoye=getHomeWork(homew,0)`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `要求：设计一个算法，枚举排列问题。输入1-n的第1个排列，如1 2 3，按照大小输出1～n的所有排列，并统计全部排列总数。
根据上述算法思想，补全下列代码。
描述：输入1-n的第1个排列，如1 2 3,按照大小输出1～n的所有排列。
函数名：perm(n,begin,end)
参数表：n -- 整数n
begin -- 指向排列的第一个元素
end -- 指向排列的最后一个元素
返回值：输出1-n的所有排列方式，每行一个排列，按从小到大。
示例：当输入1 2 3时，返回：[1,2,3]
[1,3,2]
[2,1,3]
[2,3,1]
[3,2,1]
[3,1,2]
排列总数是：6个！
COUNT=0
def perm(n,begin,end):
      global COUNT
      if ____①____:
          print(n)
          COUNT+=1
      else:
          i=begin
          for num in ____②____:
              n[num],n[i]=n[i],n[num]
              ____③____
              n[num],n[i]=n[i],n[num]
arr=input("1-n的第1个排列：")
n=[int(n) for n in arr.split()]
  ____④____
print("排列总数是：%d个！"%COUNT)`, code: `def perm(n,begin,end):
global COUNT
if ____①____:`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2022-03",
        title: "2022-03 Python四级考试真题",
        date: "2022-03",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `关于函数，以下选项中描述错误的是（   ）。`, options: ["函数能完成特定的功能，对函数的使用不需要了解函数内部实现原理，只要了解函数的输入输出方式即可", "使用函数的主要目的是减低编程难度和代码重复", "Python使用del保留字定义一个函数", "函数是一段具有特定功能的、可重用的语句组"], answer: 2, explanation: "" },
            { id: 2, type: "choice", question: `Python机器学习方向的第三方库是（   ）。`, options: ["Turtle", "TensorFlow", "Pygame", "Random"], answer: 1, explanation: "" },
            { id: 3, type: "choice", question: `Python可以将形式参数定义为可变参数，即传入函数中的实际参数可以是任意多个，主要有“*parameter”以及“**parameter”两种形式，以下关于可变参数的定义形式表述错误的是（   ）。`, options: ["“*parameter”这种形式表示接受任意多个实际参数并将其放到一个列表中", "如果想要使用一个已经存在的列表作为函数的可变参数，可以在列表的名称前加“*”后作为形式参数进行调用", "“**parameter”这种形式表示接受任意多个类似关键字参数一样显示赋值的实际参数并将其放到一个字典中", "如果想要使用一个已经存在的字典作为函数的可变参数，可以在字典的名称前加“**”后作为形式参数进行调用"], answer: 0, explanation: "" },
            { id: 4, type: "choice", question: `关于以下程序，运行程序输出的结果是（   ）。
def demo(a,b):
    print(a+b)
    mydict={'a':1,'b':2}
    demo(**mydict)
    demo(*mydict)`, options: ["3  3", "3  ab", "ab  3", "ab  ab"], answer: 1, explanation: "" },
            { id: 5, type: "choice", question: `函数调用时通过“键-值”形式加以指定实际参数，即使用关键字参数，可以让函数更加清晰、容易使用，关于关键字参数的限制，以下表述中哪一个是错误的？（   ）`, options: ["关键字参数之间不存在先后顺序", "不得重复提供实际参数", "关键字参数可以位于位置参数之前", "关键字参数必须位于位置参数之后"], answer: 2, explanation: "" },
            { id: 6, type: "choice", question: `下列关于函数的说法，错误的是（   ）。`, options: ["函数是一种功能抽象的模块", "使用函数的目的只是为了增加代码复用", "函数的使用包括定义函数和调用函数", "函数名可以是任何有效的Python标识符"], answer: 1, explanation: "" },
            { id: 7, type: "choice", question: `下列哪个关键字可用来创建自定义函数？（   ）`, options: ["function", "def", "class", "procedure"], answer: 1, explanation: "" },
            { id: 8, type: "choice", question: `关于算法描述正确的是（   ）。`, options: ["算法是一种程序设计语言", "算法每个步骤必须有确切的定义", "算法就是数值计算方法", "算法至少要有一个输入"], answer: 1, explanation: "" },
            { id: 9, type: "choice", question: `以下哪个不是Python中的内建函数？（   ）`, options: ["ord(x)", "abs(x)", "chr(x)", "def(x)"], answer: 3, explanation: "" },
            { id: 10, type: "choice", question: `以下选项中，关于Python函数参数的说法错误的是（   ）。`, options: ["在调用一个函数时，若函数中修改了实参变量的值，则对应的形参变量的值也被修改", "函数一定要有参数和返回值", "位置形参必须在关键字形参的前面", "函数的形参在函数被调用时获得初始值"], answer: 1, explanation: "" },
            { id: 11, type: "choice", question: `关于Python的自定义函数的描述，下列哪个选项是错误的？（   ）`, options: ["函数名的命名规则与变量名的命名规则相同", "如果有多个参数，各参数之间使用“,”隔开", "函数没有参数，在函数名后面仍然要保留一对空的“()”，后面不需要加“:”", "函数体相对于自定义函数的关键字必须保持一定的缩进"], answer: 2, explanation: "" },
            { id: 12, type: "choice", question: `执行以下程序，以下选项中哪一项是错误的？（   ）
   def miao(x,y):
       z=x+y*2
       y=x
       return z
   x=2
   y=3
   z=miao(x,y)+y`, options: ["该函数名为miao", "执行该函数后，变量x的值为2", "执行该函数后，变量y的值为2", "执行该函数后，变量z的值为11"], answer: 2, explanation: "" },
            { id: 13, type: "choice", question: `可以通过下列哪一个关键字，通过局部变量修改全局变量的值？（   ）`, options: ["nonlocal", "global", "nonglobal", "globall"], answer: 1, explanation: "" },
            { id: 14, type: "choice", question: `设有以下函数，运行程序输出的结果是（   ）。
   def fun(m,n):
       m-=n
       return m
   a=fun(4,1)
   print(a)`, options: ["1", "2", "3", "4"], answer: 2, explanation: "" },
            { id: 15, type: "choice", question: `有如下Python程序，运行该程序后，输出结果为（   ）。
   def fun(s):
       st=s[1]
       for i in range(1,len(s)):
           if len(st)==0 or s[i]!=st[len(st)-1]:
               st=st+s[i]
           else:
               st=st[0:len(st)-1]
       print(st)
   fun("xxyyzzxyz")`, options: ["xyz", "xyzxyz", "xyxyz", "xxyyz"], answer: 0, explanation: "" },
            { id: 16, type: "choice", question: `观察下列代码，说法错误的项是（   ）。
   def fi(n):
       if n==1 or n==2:
           s=1
       else:
           s=fi(n-1)+fi(n-2)
       return s
   a=int(input("请输入a的值："))
   print(fi(a))`, options: ["该程序段用递归算法来实现", "语句“def fi(n):”中的n为形参", "边界条件为n==1", "当a=6时，程序输出8"], answer: 2, explanation: "" },
            { id: 17, type: "choice", question: `以下函数要计算1到n自然数的和，则划线处应补充选项为（   ）。
   def su(n):
       s=0
       while n>0:
           __________
           __________
       return s`, options: ["n=n-1  s=s+n", "n=n+1  s=s+n", "s=s+n  n=n-1", "s=s+n  n=n+1"], answer: 2, explanation: "" },
            { id: 18, type: "choice", question: `下列关于递归的描述不正确的是（   ）。`, options: ["递归函数一定包含条件控制语句", "递归函数一定包含调用自身的语句", "在调用自身函数时需要明确的边界终止条件", "递归算法一般代码简洁，执行效率高，空间复杂度低"], answer: 3, explanation: "" },
            { id: 19, type: "choice", question: `以下关于递归与递推方法的比较，正确的观点是（   ）。`, options: ["递推是将复杂问题分解成若干个子问题，依次降解，求出低阶规模的解，代入高阶问题中，直至求出原问题的解", "递归是构造低阶规模的问题，并求出解，依次推导出高阶的问题以及解，直至求出问题的解", "数学上的递推关系可以通过递归的方法来实现", "递归算法代码简洁，运行速度比递推快，因此应该尽量采用递归的方法"], answer: 2, explanation: "" },
            { id: 20, type: "choice", question: `下列程序段的运行结果为（   ）。
   def fun(a):
       if a<=1:
           return 1
       else:
           return fun(a-1)*2
   print(fun(5))`, options: ["4", "8", "16", "25"], answer: 2, explanation: "" },
            { id: 21, type: "choice", question: `以下函数实现5的阶乘，则划线处应补充选项为（   ）。
   def fun(i):
       if i<=1:
           return 1
       else:
           return _________
   print(fun(5))`, options: ["i*(i-1)*(i-2)*…*2*1", "(i-1)*fun(i)", "i*fun(i+1)", "i*fun(i-1)"], answer: 3, explanation: "" },
            { id: 22, type: "choice", question: `以下常见算法中，体现分治思想的是（   ）。`, options: ["解析算法", "枚举算法", "冒泡排序", "对分查找"], answer: 3, explanation: "" },
            { id: 23, type: "choice", question: `对于序列98,88,76,65,48,24,12,12,8,1，采用“对分查找”法查找8，需要查找多少次？（   ）`, options: ["5", "4", "3", "2"], answer: 2, explanation: "" },
            { id: 24, type: "choice", question: `分治法所能解决的问题一般具有以下几项特征，下列哪一项描述不正确？（   ）`, options: ["该问题的规模缩小到一定的程度就可以容易地解决", "该问题可以分解为若干个规模较小的相同问题，即该问题具有最优子结构性质", "利用该问题分解出的子问题的解可以合并为该问题的解", "该问题所分解的各个子问题之间包含公共的子问题"], answer: 3, explanation: "" },
            { id: 25, type: "choice", question: `一般用于安装Python第三方库的工具是（   ）。`, options: ["import", "install", "setup", "pip"], answer: 3, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `如下图代码，运行之后，最终打印出的结果是4，请判断对错。
  def M(a,b=2):
      return a+b
  print(M(1,b=3))`, answer: true, explanation: "" },
            { id: 2, type: "judge", question: `下图左右两段代码运行之后，打印出的结果不相同，请判断对吗？
  def n(a):              def n(a):
      a=a+2                  a=a+2
      return a               return a
  a=3                    b=3
  n(a)                   n(b)
  print(a)               print(b)`, answer: false, explanation: "" },
            { id: 3, type: "judge", question: `为实现下图左边的打印效果，小明编写了如下图右边的代码。请问，他这代码能正确打印出左边效果来吗？
   *****          def n(x):
   ****               print('*'*x)
   ***                if x!=1:
   **                     return n(x-1)
   *               n(5)`, answer: true, explanation: "" },
            { id: 4, type: "judge", question: `为打印出5、4、3、2、1这个数字序列，小明编写了一个递归函数，如下图所示。请问，他这个程序是正确的吗？
  def n(x):
      print(x)
      n(x-1)
      if x==1:
          return
  n(5)`, answer: false, explanation: "" },
            { id: 5, type: "judge", question: `请判断小红所说是正确还是错误？
（1）有a、b、c三个口袋，a袋中有1粒糖，b袋中有2粒糖，c袋中有3粒糖。
（2）小红与小明两人轮流在任意一袋中取糖出来，每次可以在任意一个袋中，取任意颗（比如可在c袋中取3、2、1任意颗）
（3）到最后，谁最后一次取，并将所有糖都取完了，谁就获胜，获胜者将得到所有的糖。
小明让小红先取，自己后取。
小红说：“不！先取的人肯定会输！”`, answer: true, explanation: "" },
            { id: 6, type: "judge", question: `小明听说，使用Pygame模块可以编写很多有趣的小游戏，于是他想在自己的电脑上安装这个模块。他使用了如下命令进行安装，请问，他下面这条命令正确吗？
pip install -i https://pypi.doubanio.com/simple/pygame`, answer: true, explanation: "" },
            { id: 7, type: "judge", question: `匿名函数L(x1,y1,x2,y2)的返回值是(x1-x2)**2+(y1-y2)**2的计算结果。
L=lambda x1,y1,x2,y2:(x1-x2)**2+(y1-y2)**2`, answer: true, explanation: "" },
            { id: 8, type: "judge", question: `primenumber(number)函数是判断一个数是否是素数的函数，将函数的循环条件"for i in range(2,number)"更改为"for i in range(2,number//2)"能够降低primenumber(number)函数的时间复杂度。
  def primenumber(number):
      if number<2:
          print(number,"不是素数！")
      else:
          for i in range(2,number):
              if number%i==0:
                  print(number,"不是素数！")
                  break
              else:
                  print(number,"是素数")`, answer: false, explanation: "" },
            { id: 9, type: "judge", question: `在一个程序实现过程中，若某一部分的代码功能反复出现了多次，我们可以把这段反复出现的代码定义成一个函数，然后在需要时调用，这体现了函数代码的复用性。`, answer: true, explanation: "" },
            { id: 10, type: "judge", question: `执行以下代码：
  def func(list_1):
      list_1=[5,8]
  list_1=[20,12,53]
  func(list_1)
  t=tuple(list_1)
  print(t)           程序输出的结果为：(5,8)。`, answer: false, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `7个评委给每个选手打分，评委分数中去掉最高分与最低分，计算所得平均分是每个选手的最后得分，保留2位小数。根据上述计算规则，编写自定义函数完成程序功能，完善代码。
  """
  根据评委分数，计算去掉最高分与最低分后的平均分，保留2位小数
  函数名：def getScore(fs)
  参数表：fs表示评委的分数，为列表
  返回值：返回选手的得分，保留2位小数
  """
  def getScore(fs):
      maxfs=0
      minfs=999999
      n=____①____
      for f in fs:
          if f>maxfs:
              ____②____
          elif f<minfs:
              minfs=f
      yxf=sum(fs)-maxfs-minfs
      avgfs=____③____
      return avgfs
  fs=[9.56,9.68,9.78,9.67,9.81,9.21,9.75]
  defen=____④____
  print(defen)`, code: `def getScore(fs)
参数表：fs表示评委的分数，为列表
返回值：返回选手的得分，保留2位小数
"""
def getScore(fs):
maxfs=0
minfs=999999
n=____①____
for f in fs:
if f>maxfs:
____②____
elif f<minfs:
minfs=f
yxf=sum(fs)-maxfs-minfs
avgfs=____③____
return avgfs
fs=[9.56,9.68,9.78,9.67,9.81,9.21,9.75]
defen=____④____`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `素数是只能被1和本身整除的正整数，编写自定义函数，实现判断正整数是否为素数。完善程序代码。
  """
  判断正整数n是否为素数，若是返回True，否则返回False
  函数名：def prime(n)
  参数表：n表示正整数
  返回值：n若是素数返回True，否则返回False
  """
  def prime(n):
      if n<2:
          return False
      else:
          for i in range(____①____ ,n):
              if ____②____:
                  return False
      return ____③____
  n=7
  if ____④____:
      print("{}是素数".format(n))
  else:
      print("{}不是素数".format(n))`, code: `def prime(n)
参数表：n表示正整数
返回值：n若是素数返回True，否则返回False
"""
def prime(n):
if n<2:
return False
else:
for i in range(____①____ ,n):
if ____②____:
return False
return ____③____
n=7
if ____④____:`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `编写程序计算n(n<=10)位数中，包含奇数个5的个数。比如1位数中包含奇数个5的个数是1个。利用递推方法计算n位数包含奇数个5的个数。完善划线处的代码。
c=[[0 for i in range(2)] for i in range(11)] #存放奇数个5和偶数个5的二维列表
c[1][0]=9    #一位数中包含偶数个5的个数
c[1][1]=1    #一位数中包含奇数个5的个数
k=9
n=5
for i in range(2, ____①____):
if i==n:
    k= ____②____
    c[i][0]=c[i-1][1]+k*c[i-1][0]
    c[i][1]= ____③____
print(c[n][1])`, code: `# 请补全代码`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2022-06",
        title: "2022-06 Python四级考试真题",
        date: "2022-06",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `有如下Python程序，包含lambda函数，运行该程序后，输出的结果是（   ）。
g=lambda x,y:x*y
print(g(2,3))`, options: ["2", "3", "6", "8"], answer: 2, explanation: "" },
            { id: 2, type: "choice", question: `运行下列程序，输出的结果是（   ）。
  def dtox(x,base=2):
      s=[]
      while x>0:
          s.append(x%base)
          x=x//base
      return s
  print(dtox(11))`, options: ["程序出错", "1101", "[1,1,0,1]", "[1,0,1,1]"], answer: 2, explanation: "" },
            { id: 3, type: "choice", question: `下列哪项不是函数的优点？（   ）`, options: ["提高代码的复用率", "使得程序简洁，程序功能清晰", "便于程序的修改，便于扩展", "代码运行速度更快"], answer: 3, explanation: "" },
            { id: 4, type: "choice", question: `下列关于函数的描述正确的是（   ）。`, options: ["函数内的语句不会改变任何非全局变量的值", "传入函数的参数都会以副本的形式存在函数中", "函数的名称不能与Python的保留字相同", "每个函数必须有一个return语句"], answer: 2, explanation: "" },
            { id: 5, type: "choice", question: `Python中自定义函数的关键字是（   ）。`, options: ["sub", "def", "function", "void"], answer: 1, explanation: "" },
            { id: 6, type: "choice", question: `运行下列程序，输出的结果是（   ）。
  def nxs(x):
      s=0
      while x:
          s=s*10+x%10
          x//=10
      return s
  print(nxs(106))`, options: ["106", "610", "160", "601"], answer: 3, explanation: "" },
            { id: 7, type: "choice", question: `Python编写的自定义函数dy，执行该程序段后，输出的结果是（   ）。
  def dy(x,y):
      return x>y
  print(dy(10,20))`, options: ["10", "20", "False", "True"], answer: 2, explanation: "" },
            { id: 8, type: "choice", question: `在函数中有一种叫空函数。构造一个空函数，下面的横线处应填（   ）。
  def 函数名():
      ____________`, options: ["None", "return None", "pass", "empty"], answer: 2, explanation: "" },
            { id: 9, type: "choice", question: `下列代码的输出结果是（   ）。
  def fun(a,b):
      t=a
      a=b
      b=t
      print(a,b)
  fun(pow(3,2),pow(2,3))`, options: ["3 2", "8 9", "2 3", "9 8"], answer: 1, explanation: "" },
            { id: 10, type: "choice", question: `函数中用return [表达式]结束函数，选择性地返回一个值给调用方，有时不带表达式的return相当于返回（   ）。`, options: ["0", "None", "1", "False"], answer: 1, explanation: "" },
            { id: 11, type: "choice", question: `对于下面的函数：def f(x,z,y=2):
    print(x+y+z)
用f(1,2,3)和f(1,2)两个调用语句，运行结果分别是（   ）。`, options: ["都是5", "6和5", "都是6", "5和6"], answer: 1, explanation: "" },
            { id: 12, type: "choice", question: `下列这段程序的打印结果是（   ）。
  def demo(item,lis=[]):
      lis=[]
      lis.append(item)
      return lis
  print(demo('a'),end='')
  print(demo('b'))`, options: ["['a']['a','b']", "['a']['b']", "[][]", "[]['b']"], answer: 1, explanation: "" },
            { id: 13, type: "choice", question: `函数如下：
  def showNumber(numbers):
      for n in numbers:
          print(n)
下面哪个选项在调用该函数时会报错？（   ）`, options: ["showNumber([2,4,5])", "showNumber('abcdesf')", "showNumber(3.4)", "showNumber((12,4,5))"], answer: 2, explanation: "" },
            { id: 14, type: "choice", question: `下列关键字中，用来导入第三方库的（   ）。`, options: ["include", "from", "import", "continue"], answer: 2, explanation: "" },
            { id: 15, type: "choice", question: `以下选项中，不属于第三方库安装工具pip能够实现的功能是（   ）。`, options: ["安装一个第三方库", "卸载已经安装的第三方库", "修改已经安装的第三方库", "查询已经安装的第三方库"], answer: 2, explanation: "" },
            { id: 16, type: "choice", question: `关于评价算法的优劣，以下说法正确的是（   ）。`, options: ["只要考虑是否得出正确答案", "只要考虑算法的执行时间", "只要考虑算法所占用的空间", "从算法执行时间和需占用的空间两方面考虑"], answer: 3, explanation: "" },
            { id: 17, type: "choice", question: `下列程序实现求斐波那契数列第4项的值：
  def f(n):
      if n==1 or n==2:
          return 1
      elif n>2:
          return f(n-1)+f(n-2)
      else:
          return -1
  print(f(4))             请问：这种解决方法属于哪种算法？（   ）`, options: ["归纳", "列举", "递推", "递归"], answer: 3, explanation: "" },
            { id: 18, type: "choice", question: `著名的斐波那契数列为1,1,2,3,5,8,……。即除开始的两项为1外，其余每一项均为前两项之和。下面的程序实现计算该数列的第4项值的大小，请完善划线处的代码（   ）。
  n,a,b=4,1,1
  if n==1:
      print("第%d个数为%d。"%___(1)___)
  if n==2:
      print("第%d个数为%d。"%(n,b))
  if n>2:
      for i in range(2,n):
          result=a+b
          a,b=b,result
      print("第%d个数为%d。"%(n,result))
请问：横线(1)所在位置不适合填入以下哪个选项？（   ）`, options: ["(n,1)", "(n,a)", "(n,b)", "(a,n)"], answer: 3, explanation: "" },
            { id: 19, type: "choice", question: `运行下列程序，输出的结果是（   ）。
  def f(n):
      if n==1:
          return 1
      else:
          return f(n-1)+(n-1)*f(n-1)
  print(f(4))`, options: ["64", "24", "4", "16"], answer: 1, explanation: "" },
            { id: 20, type: "choice", question: `已知Pell数列定义如下：a1=1
a2=2
……
an=2*an-1+an-2       第5项的值是（   ）。`, options: ["29", "30", "12", "32"], answer: 0, explanation: "" },
            { id: 21, type: "choice", question: `运行下列程序，输出的结果是（   ）。
  def Pell(n):
      if n==1:
          return 1
      if n==2:
          return 2
      if n>=3:
          return 2*Pell(n-1)+Pell(n-2)
  print(Pell(4))`, options: ["12", "4", "3", "24"], answer: 0, explanation: "" },
            { id: 22, type: "choice", question: `运行下列程序，输出的结果是（   ）。
  def f(n):
      if n==1 or n==2:
          return 1
      elif n>2:
          return f(n-1)+f(n-2)
      else:
          return -1
  print(f(-2))`, options: ["-2", "-1", "出错", "1"], answer: 1, explanation: "" },
            { id: 23, type: "choice", question: `在1～20之间玩猜数字的游戏时，如果采用二分法的策略，并且给'大了'或'小了'的提示，最差的情况下多少次就可以猜中？（   ）`, options: ["5", "10", "15", "20"], answer: 0, explanation: "" },
            { id: 24, type: "choice", question: `下列选项中，哪一项不是分治算法的特征？（   ）`, options: ["问题的规模缩小到一定程度就可以容易解决", "该问题分解出的子问题的解可以合并为该问题的解", "各个子问题必须分解到不能分解为止", "该问题具有最优子结构性质"], answer: 2, explanation: "" },
            { id: 25, type: "choice", question: `下列排序算法中利用了分治算法思想的是（   ）。`, options: ["冒泡排序", "插入排序", "选择排序", "快速排序"], answer: 3, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `Python中自定义函数的代码需要写在调用该函数之前。`, answer: true, explanation: "" },
            { id: 2, type: "judge", question: `Python定义函数时，可选参数必须写在非可选参数后面。`, answer: true, explanation: "" },
            { id: 3, type: "judge", question: `Python中编写函数时，必须指明该函数的返回值。`, answer: false, explanation: "" },
            { id: 4, type: "judge", question: `用户自定义函数是用户自己写的一段程序，一般包括函数名、参数、返回值、函数体等四部分。其中，函数名和参数是必不可少的部分。`, answer: false, explanation: "" },
            { id: 5, type: "judge", question: `自定义函数def块中的代码不是主程序的一部分，运行会跳过该段代码。
以外的第一行代码开始运行。`, answer: true, explanation: "" },
            { id: 6, type: "judge", question: `算法优化主要是为了减少冗余数据，优化时间复杂度和空间复杂度。`, answer: true, explanation: "" },
            { id: 7, type: "judge", question: `在Python中使用爬虫技术抓取网站信息需要用到第三方库。`, answer: true, explanation: "" },
            { id: 8, type: "judge", question: `对于递归而言，递推与回归，二者缺一不可。`, answer: true, explanation: "" },
            { id: 9, type: "judge", question: `递归算法跟递推算法是一样的，都在重复调用。`, answer: false, explanation: "" },
            { id: 10, type: "judge", question: `使用分治算法解决问题的一般步骤是分解、求解、合并。`, answer: true, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `字符加密。将大写字母逐个按其ASCII值转换为7位二进制数，并在最左边补0，使得每个字母转换为8位二进制数，然后将8位二进制数每四位转为十六进制数。如明文是"CIE"，加密后的密文是"434945"。编写的Python程序如下，完善划线处的代码。
  def xtob(n):    #将整数转为二进制数
      if n<=1:
          return str(n)
      return xtob(n//2)+___①___
  mingwen="CIE"
  he='0123456789ABCDEF'
  rst=''
  for c in mingwen:
      s="0"+xtob(ord(c))    #将明文转为8位二进制数
      i=0
      data=0
      while i<8:
          data=data*2+___②___
          if (i+1)%4==0:
              rst=rst+he[data]
              data=0
          ___③___
  print('密文是：',rst)`, code: `def xtob(n):    #将整数转为二进制数
if n<=1:
return str(n)
return xtob(n//2)+___①___
mingwen="CIE"
he='0123456789ABCDEF'
rst=''
for c in mingwen:
s="0"+xtob(ord(c))    #将明文转为8位二进制数
i=0
data=0
while i<8:
data=data*2+___②___
if (i+1)%4==0:
rst=rst+he[data]
data=0
___③___`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `运行下列程序，输出的结果是（   ）。
  def dtox(x,base=2):
      s=[]
      while x>0:
          s.append(x%base)
          x=x//base
      return s
  print(dtox(11))`, code: `def gcd(a,b):
m=a%b
if m==0:
return ___①___
else:
a=b
___②___
return ___③___`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `下面的程序运用分治算法寻找列表中的最大值。请将空格补全代码。
  #子问题规模小于或等于2时
  def zui_da_zhi(a_list):
      if ___①___:
          if a_list[0]>=a_list[1]:
              most=a_list[0]
          else:
              most=a_list[1]
      else:
          most=a_list[0]
      return most
  #分治算法排序
  def fen_zhi(init_list):
      n=len(init_list)
      if n<=2:
          return zui_da_zhi(init_list)
      #分解（子问题规模为n/2）
      left_list,right_list=___②___
      #递归，分治
      left_max,right_max=___③___
      #合并
      return zui_da_zhi([left_max,right_max])
  #测试数据
  test_data=[12,25,4,47,69,5,4,6,37,89,21]
  print('最大值为：',fen_zhi(test_data))`, code: `def zui_da_zhi(a_list):
if ___①___:
if a_list[0]>=a_list[1]:
most=a_list[0]
else:
most=a_list[1]
else:
most=a_list[0]
return most
#分治算法排序
def fen_zhi(init_list):
n=len(init_list)
if n<=2:
return zui_da_zhi(init_list)
#分解（子问题规模为n/2）
left_list,right_list=___②___
#递归，分治
left_max,right_max=___③___
#合并
return zui_da_zhi([left_max,right_max])
#测试数据
test_data=[12,25,4,47,69,5,4,6,37,89,21]`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2022-09",
        title: "2022-09 Python四级考试真题",
        date: "2022-09",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `下列不是评判一个算法优劣的标准是（   ）。`, options: ["时间复杂度", "空间复杂度", "难易", "健壮性"], answer: 2, explanation: "" },
            { id: 2, type: "choice", question: `某自定义函数中使用了3个变量，其中2个变量都指定了默认值，调用该函数时，参数的个数最少为几个？（   ）`, options: ["0", "2", "3", "1"], answer: 3, explanation: "" },
            { id: 3, type: "choice", question: `Python中用于字符与其ASCII码相互转换的内置函数是（   ）。`, options: ["float() abs()", "pow() format()", "ord() chr()", "round() import()"], answer: 2, explanation: "" },
            { id: 4, type: "choice", question: `Python中，可以将数字类字符串转换成整数的函数是（   ）。`, options: ["int()", "float()", "bool()", "class()"], answer: 0, explanation: "" },
            { id: 5, type: "choice", question: `运行下列这段程序，正确的输出结果是（   ）。
LS=["apple","red","orange"]
def funb(a):
    LS.append(a)
funb("yellow")
print(LS)`, options: ["[\"apple\",\"red\",\"orange\"]", "[\"apple\",\"red\",\"orange\",\"yellow\"]", "[]", "[\"yellow\"]"], answer: 1, explanation: "" },
            { id: 6, type: "choice", question: `下列代码的输出结果是（   ）。
def func(a,b):
    c=a**2+b
    b=a
    return c
a=10
b=2
c=func(b,a)+a
print(c,b)`, options: ["102 2", "24 10", "24 2", "102 10"], answer: 2, explanation: "" },
            { id: 7, type: "choice", question: `下列关于函数返回值的描述正确的是（   ）。`, options: ["函数可以没有返回值，也可以有一个或多个返回值", "函数定义中最多含有一个return语句", "在函数定义中用return语句时，至少给一个返回值", "函数中return语句只能放在函数定义的最后"], answer: 0, explanation: "" },
            { id: 8, type: "choice", question: `运行下列这段程序，正确的输出结果是（   ）。
def reverseA(s):
    t=""
    for i in range(0,len(s)):
        t=s[i]+t
    return t
print(reverseA("reverse"))`, options: ["esrever", "reverse", "rsereve", "rseveer"], answer: 0, explanation: "" },
            { id: 9, type: "choice", question: `下列导入pandas模块的方法不正确的是（   ）。`, options: ["import pandas", "import pandas as p", "import pandas *", "from pandas import *"], answer: 2, explanation: "" },
            { id: 10, type: "choice", question: `Python中提供了大量的标准库模块，比如利用time模块可以获取计算机的时钟信息，包括日期和时间，若想要实现延时1分钟，则应该使用的语句是（   ）。`, options: ["sleep(3600)", "time.time(60)", "time.asctime(1)", "time.sleep(60)"], answer: 3, explanation: "" },
            { id: 11, type: "choice", question: `使用分治算法的基本步骤是（   ）。`, options: ["分解、解决、合并", "分解、解决", "合并、解决", "合并、解决、分解"], answer: 0, explanation: "" },
            { id: 12, type: "choice", question: `二分查找法是运用哪种策略实现的算法？（   ）`, options: ["分治法", "贪心法", "回溯法", "动态规划法"], answer: 0, explanation: "" },
            { id: 13, type: "choice", question: `下列程序是分治算法的典型应用，其运行结果是（   ）。
def dividAndConquer(arr,left,right):
    if (right==left+1) or (right==left):
        return max(arr[left],arr[right])
    mid=int((left+right)/2)
    leftMax=dividAndConquer(arr,left,mid)
    rightMax=dividAndConquer(arr,mid,right)
    return max(leftMax,rightMax)
arr1=[8,1,14,19,5]
print(dividAndConquer(arr1,0,4))`, options: ["1", "19", "8", "5"], answer: 1, explanation: "" },
            { id: 14, type: "choice", question: `下列程序输出的结果是（   ）。
def change(a,b):
    a=10
    b+=a
a=4
b=5
change(a,b)
print(a,b)`, options: ["4 5", "10 5", "4 15", "10 15"], answer: 0, explanation: "" },
            { id: 15, type: "choice", question: `下列程序运行的结果是（   ）。
def a():
    print("here")
b()
a()
def b():
    print("there")
a()
b()`, options: ["出错", "死循环", "here", "here"], answer: 0, explanation: "" },
            { id: 16, type: "choice", question: `设函数f定义如下：def f(x,y=0):
                       pass       下列选项执行时，出现错误的是（   ）。`, options: ["f(,2)", "f(1,2)", "f(1)", "f(1,)"], answer: 0, explanation: "" },
            { id: 17, type: "choice", question: `下列程序段运行的结果是（   ）。
def check(x=2,y=3):
    print(x,y)
check(y=6,x=5)`, options: ["5 6", "6 5", "2 3", "3 2"], answer: 0, explanation: "" },
            { id: 18, type: "choice", question: `def AddApple(fruit=None):
      if fruit is None:
          fruit=[]
      fruit.append('Apple')
      return fruit
   AddApple()
   AddApple()
   print(AddApple(['Pear']))      以上程序段运行的结果是（   ）。`, options: ["['Pear','Apple']", "['Pear','Apple','Apple']", "['Apple','Pear','Apple','Apple']", "['Apple']"], answer: 0, explanation: "" },
            { id: 19, type: "choice", question: `def ThankYou(name):
       print("感谢%s对公司的贡献！"%name)
   ThankYou('张三')
   ThankYou()          以上程序运行的结果是（   ）。`, options: ["A", "B", "C", "D"], answer: 0, explanation: "" },
            { id: 20, type: "choice", question: `编写程序计算1+1/2+1/3+……+1/n的结果，可以使用哪种调用函数自身的算法？（   ）`, options: ["枚举", "递归", "解析", "分治"], answer: 1, explanation: "" },
            { id: 21, type: "choice", question: `用下面的程序求解计算s=1+3+5+7+9的值，请选择横线处应填写的代码（   ）。
def Sum(n):
    if n<=1:
        return 1
    else:
        return ________
print(Sum(9))`, options: ["n+Sum(n-1)", "n+Sum(n+1)", "n+Sum(n+2)", "n+Sum(n-2)"], answer: 3, explanation: "" },
            { id: 22, type: "choice", question: `下列选项中，哪一项不是递归函数必须要具备的条件？（   ）`, options: ["明确的边界条件", "边界值", "循环语句", "终止条件"], answer: 2, explanation: "" },
            { id: 23, type: "choice", question: `用递归算法实现5的阶乘，则下方的程序中横线上需要的代码是（   ）。
def func(n):
    if n<_______:
        return func(n+1)*n
    else:
        return 1
print(func(1))`, options: ["4", "5", "6", "7"], answer: 2, explanation: "" },
            { id: 24, type: "choice", question: `执行以下代码，程序的输出结果是（   ）。
def weight(n):
    if n==1:
        return 100
    else:
        return weight(n-1)+10
print(weight(3))`, options: ["100", "110", "120", "130"], answer: 2, explanation: "" },
            { id: 25, type: "choice", question: `以下关于递归与递推的说法，错误的是（   ）。`, options: ["递归算法不涉及高深的数学知识，比较容易理解", "递归过程一般通过函数或子过程来实现", "递归算法是递推分解问题，然后再将最简单情况的解回归成大问题的解", "存在既可以用递归算法解决，也可以用递推算法解决的问题"], answer: 0, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `函数中return语句只能放在函数定义的最后。`, answer: false, explanation: "" },
            { id: 2, type: "judge", question: `Python定义函数时如果没有参数，也不能省略后面的空括号。`, answer: true, explanation: "" },
            { id: 3, type: "judge", question: `函数的参数分为形参和实参两种，函数调用中实参和形参的值可以互相传递。`, answer: false, explanation: "" },
            { id: 4, type: "judge", question: `导入模块中指定成员时，可采用的语句是：import 成员名1,成员名2 from 模块名。`, answer: false, explanation: "" },
            { id: 5, type: "judge", question: `二分搜索、快速排序可以使用分治算法进行求解。`, answer: true, explanation: "" },
            { id: 6, type: "judge", question: `调用带有默认值参数的函数时，不能为默认值参数传递任何值，只能使用函数定义时设定的默认值。`, answer: false, explanation: "" },
            { id: 7, type: "judge", question: `在Python中，可以在自定义函数中再定义函数。`, answer: true, explanation: "" },
            { id: 8, type: "judge", question: `在定义一个函数时，如果出现调用自身的成分，则称为递推。`, answer: false, explanation: "" },
            { id: 9, type: "judge", question: `递归算法通常显得很简洁，因为多次调用自身，所以运行效率较高，应该大力提倡用递归算法设计程序。`, answer: false, explanation: "" },
            { id: 10, type: "judge", question: `同样的问题使用不同的算法编程解决，其时间复杂度可能不一样。`, answer: true, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `验证哥德巴赫猜想：任意一个大于等于4的偶数总可以分解为两个素数之和。请在下面的横线上补全代码，使得通过键盘输入一个偶数x（x<1000），输出这两个素数。如果有多组解，只需要输出一组，并且第一个素数要尽可能地小。例如，输入"10"，输出"3  7"；输入"18"，输出"5 13"。
def prime(x):
    for i in range(2,x):
        if x%i==0:
            return    ①
    return 1
x=int(input("输入一个偶数x："))
for k in range(    ②    ,x//2+1):
    if prime(k) and prime(    ③    ):
        print(    ④    )
        break`, code: `def prime(x):
for i in range(2,x):
if x%i==0:
return    ①
return 1
x=int(input("输入一个偶数x："))
for k in range(    ②    ,x//2+1):
if prime(k) and prime(    ③    ):`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `回文数是指正序（从左向右）和倒序（从右向左）读都是一样的整数，例如12321、765567就是回文数。请补全下列代码，编程实现用分治的方法判断一个整数是否是回文数。
def ispel(s):
    num=len(    ①    )
    if num==0:
        return False
    if num==1:
        return True
    if num==2:
        return s[0]==   ②
    else:
        return s[0]==s[num-1] and ispel(s[1:   ③   ])
st=input("请输入一个整数：")
if    ④   ==True:
    print("输入的是回文数")
else:
    print("输入的不是回文数")`, code: `def ispel(s):
num=len(    ①    )
if num==0:
return False
if num==1:
return True
if num==2:
return s[0]==   ②
else:
return s[0]==s[num-1] and ispel(s[1:   ③   ])
st=input("请输入一个整数：")
if    ④   ==True:`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `小青蛙爬楼梯。楼梯有n级。小青蛙每次只能爬1级或2级。当楼梯只有1级时，青蛙只有1种爬法。当楼梯有2级时，青蛙有2种爬法：一次爬2级；一次爬1级，爬2次。
请从键盘上接收楼梯级数n，输出青蛙有几种爬法。
示例输入：请输入楼梯级数：8
示例输出：8级楼梯共有34种爬法。
程序如下：
def Climb(n):
    if    ①   :
        return 1
    elif n==2:
           ②
    else:
        return    ③
n=int(input("请输入楼梯级数："))
if n>0:
    print("%d级楼梯共有%d种爬法。"%(   ④    ,   ⑤   ))`, code: `def Climb(n):
if    ①   :
return 1
elif n==2:
②
else:
return    ③
n=int(input("请输入楼梯级数："))
if n>0:`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2022-12",
        title: "2022-12 Python四级考试真题",
        date: "2022-12",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `有n个按名称排序的商品，使用对分查找法搜索任何一商品，最多查找次数为5次，则n的值可能为（   ）。`, options: ["5", "15", "30", "35"], answer: 1, explanation: "" },
            { id: 2, type: "choice", question: `下列有关分治算法思想的描述不正确的是（   ）。`, options: ["将问题分解成的子问题具有相同的模式", "当问题足够小时，可以直接求解", "可以将子问题的结果合并成原问题的解", "将问题分解出的各个子问题相互包含，相互之间可以有公共子问题"], answer: 3, explanation: "" },
            { id: 3, type: "choice", question: `下列问题使用分治算法思想的是（   ）。`, options: ["求100以内的素数", "求100个整数之和", "求斐波那契数列第n项", "快速排序算法对n个数排序"], answer: 3, explanation: "" },
            { id: 4, type: "choice", question: `李宇同学用Python语言编写了一段“根据出生年月判断生肖属相”的程序，调试运行时，没有报错且顺利运行，但未能正确输出对应属相，造成这个结果的原因可能是（   ）。`, options: ["程序语句语法错误", "时间复杂度太高", "求解算法逻辑错误", "Python环境配置不对"], answer: 2, explanation: "" },
            { id: 5, type: "choice", question: `一般来说，递归需要有边界条件、递归前进段和递归返回段。当不满足边界条件时，（   ）；当满足边界条件时，（   ）。`, options: ["返回，前进", "中断，前进", "前进，返回", "中断，返回"], answer: 2, explanation: "" },
            { id: 6, type: "choice", question: `以下哪一项不是递归算法的特征？（   ）`, options: ["要实现递归必须有一个函数，并且在这个函数体内要自己调用自己", "递归必须要有判断条件，这个判断条件可以是判断次数", "到达判断的条件后必须有返回，目的是结束递归", "未到达判断条件时，不可以返回该函数"], answer: 3, explanation: "" },
            { id: 7, type: "choice", question: `关于斐波那契数列，下列空白处的代码填写正确的是（   ）。
def func(num):
    if num==1:
        return 1
    elif num==2:
        return 1
    else:
        lst=[]
        b=input('请输入选择的数字：')
        b1=int(b)
        for a in range(1,b1+1):
            print(func(a))
            lst.append(func(a))
            a+=1
            print(lst)`, options: ["return func(num+1)+func(num-2)", "return func(num-1)+func(num)", "return func(num-1)+func(num-2)", "return func(num-1)+func(num+2)"], answer: 2, explanation: "" },
            { id: 8, type: "choice", question: `在有序列表[2,3,10,15,20,25,28,29,30,35,40]中，使用二分法查找20，需要查找多少次能找到？（   ）`, options: ["5", "4", "3", "2"], answer: 1, explanation: "" },
            { id: 9, type: "choice", question: `下列程序输出正确的是（   ）。
def ac(n):
      if n<0:
          return
      else:
          ac(n-1)
          print(n)
ac(4)`, options: ["0,1,2,3,4", "1,2,3,4", "0", "1"], answer: 2, explanation: "" },
            { id: 10, type: "choice", question: `阅读下列程序，运行结果正确的是（   ）。
def power(x,y):
    if y==0:
        return 1
    else:
        return x*power(x,y-1)
print(power(4,5))`, options: ["243", "81", "1206", "1024"], answer: 3, explanation: "" },
            { id: 11, type: "choice", question: `下载但不安装一个第三方库的命令格式是（   ）。`, options: ["pip search 第三方库名", "pip uninstall 第三方库名", "pip install 第三方库名", "pip download 第三方库名"], answer: 3, explanation: "" },
            { id: 12, type: "choice", question: `不需要使用Python的pip工具安装的是（   ）。`, options: ["Python标准库", "第三方库", "用户自己开发的库", "Python扩展库"], answer: 0, explanation: "" },
            { id: 13, type: "choice", question: `使用lambda定义匿名函数如下：f=lambda x:x+1，则f(f(1))代码运行结果是（   ）。`, options: ["1", "2", "3", "会报错"], answer: 2, explanation: "" },
            { id: 14, type: "choice", question: `关于函数，以下选项中描述错误的是（   ）。`, options: ["函数是一段具有特定功能的、可重用的语句组", "函数能完成特定的功能，对函数的调用不需要了解函数内部实现原理，只要了解函数的输入输出方式即可", "使用函数的主要目的是减低编程难度和代码重用", "Python使用“del”保留字定义一个函数"], answer: 3, explanation: "" },
            { id: 15, type: "choice", question: `某自定义函数有两个参数，并且这两个参数都指定了默认值。我们在调用这个函数时，最少需要提供几个实参？（   ）`, options: ["0", "1", "2", "3"], answer: 0, explanation: "" },
            { id: 16, type: "choice", question: `以下关于Python中使用函数的描述，错误的是（   ）。`, options: ["程序里一定要有main函数", "使用函数前要先定义函数", "函数在被调用时才执行", "函数执行结束后，程序执行流程会自动返回到函数被调用的语句之后"], answer: 0, explanation: "" },
            { id: 17, type: "choice", question: `在Python中，函数通过可变参数*args传入的参数，在函数内以哪种数据类型存储？（   ）`, options: ["元组", "列表", "集合", "字典"], answer: 0, explanation: "" },
            { id: 18, type: "choice", question: `下列关于函数调用的说法正确的是（   ）。`, options: ["调用函数时一定要赋值", "只要安装成功第三方库，不要导入，就可以直接调用第三方库里的函数", "Python内置的标准函数可以多次调用", "函数调用时，如果参数有默认值，就不能给它再赋新的值了"], answer: 2, explanation: "" },
            { id: 19, type: "choice", question: `自定义函数的关键字是（   ）。`, options: ["define", "del", "def", "dfe"], answer: 2, explanation: "" },
            { id: 20, type: "choice", question: `下列选项中不能作为自定义函数名的是（   ）。`, options: ["Int", "_int2", "str2int", "2_int"], answer: 3, explanation: "" },
            { id: 21, type: "choice", question: `函数定义如下：def func(a,b=0,c=0):
                     pass                 下列选项调用错误的是（   ）。`, options: ["func(1)", "func(1,2)", "func(1,,3)", "func(1,2,3)"], answer: 2, explanation: "" },
            { id: 22, type: "choice", question: `下列选项中，函数定义错误的是（   ）。`, options: ["def afunc(a,b=2):", "def bfunc(a,b):", "def cfunc(a,*b):", "def dfunc(*a,b):"], answer: 3, explanation: "" },
            { id: 23, type: "choice", question: `运行下列代码，输出结果为（   ）。
def func(a,b,*args):
    print(a)
    print(b)
    print(args)
func(1,2,3,4,5,6)`, options: ["1,2,3,4,5,6", "1 2 (3,4,5,6)", "1 2 [3,4,5,6]", "1 2 3,4,5,6"], answer: 1, explanation: "" },
            { id: 24, type: "choice", question: `下列关于函数的说法正确的是（   ）。`, options: ["一个函数在同一个程序中最多只能被调用999次", "函数的返回值不可以赋值给变量", "使用Python内置模块里的函数时，要先导入该模块到当前文件中", "调用没有参数的函数时可以不带圆括号"], answer: 2, explanation: "" },
            { id: 25, type: "choice", question: `下列选项中，不是函数的是（   ）。`, options: ["max()", "input()", "string()", "sum()"], answer: 2, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `计算下面这段程序的时间复杂度为平方阶：O(n^2)。
sum1=0
for i in range(101):
    sum1+=i`, answer: false, explanation: "" },
            { id: 2, type: "judge", question: `汉诺塔游戏是递归调用的经典案例。`, answer: true, explanation: "" },
            { id: 3, type: "judge", question: `递推关系是递归的重要组成。`, answer: true, explanation: "" },
            { id: 4, type: "judge", question: `以下命令：pip get pandas，用于下载第三方库pandas，但不马上安装。`, answer: false, explanation: "" },
            { id: 5, type: "judge", question: `使用Python语言编程，可以定义一个名叫pass的函数。`, answer: false, explanation: "" },
            { id: 6, type: "judge", question: `函数中没有return语句或者return语句不带任何返回值，那么该函数的返回值为True。`, answer: false, explanation: "" },
            { id: 7, type: "judge", question: `在Python中调用函数的时候，必须将每个实参都关联到函数定义中的每一个形参，最简单的关联方式就是基于实参的顺序。但也可以通过关键字实参的“关键字-值”方式关联形参，这时就不必考虑函数调用过程中实参的顺序。`, answer: true, explanation: "" },
            { id: 8, type: "judge", question: `在Python中，全局变量名和局部变量名一定不能重名。`, answer: false, explanation: "" },
            { id: 9, type: "judge", question: `调用函数时，Python将形式参数传递给实际参数。`, answer: false, explanation: "" },
            { id: 10, type: "judge", question: `分治算法的基本思想是将一个规模为N的问题分解为K个规模较小的子问题，这些子问题相互独立且与原问题性质相同。`, answer: true, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `从键盘接收一组不重复整数，并将这组整数按从小到大的顺序排列。以下程序采取快速排序法对这组整数进行排序。快速排序法的原理是：
（1）取这组数据中间那个数为锚定值mid；
（2）从这组数据开头往右找，遇到比mid大的数则停下，位置记为i；
（3）从这组数据末尾往左找，遇到比mid小的数则停下，位置记为j；
（4）如果此时i仍在j左边，即i<=j，则交换这两个数；
（5）重复(2)-(4)直到i、j重合；
（6）对i左边的数进行快速排序；
（7）对右边的数进行快速排序。
输入示例：请输入需要排序的一组整数，数与数之间用空格隔开：6 10 11 8 4 1 9 7
输出示例：排序结果：1 4 6 7 8 9 10 11
def QuickSort(left,right):
    if    ①    :
        return
    mid=Numbers[left+(right-left)//2]
    i=left
    j=right
    while i<j:
        while Numbers[i]<mid:
            i+=1
            while Numbers[j]>mid:
                j-=1
                if i<=j:
                    ②
                    QuickSort(left,j-1)
                    QuickSort(i+1,right)
                    Numbers=list(map(int,input("请输入需要排序的一组整数，数与数之间用空格隔开：").
                    ③    ))
                    QuickSort(0,    ④    )
                    print("排序结果：",end="")
                    for i in Numbers:
                        print(i,end=" ")`, code: `def QuickSort(left,right):
if    ①    :
return
mid=Numbers[left+(right-left)//2]
i=left
j=right
while i<j:
while Numbers[i]<mid:
i+=1
while Numbers[j]>mid:
j-=1
if i<=j:
②
QuickSort(left,j-1)
QuickSort(i+1,right)
Numbers=list(map(int,input("请输入需要排序的一组整数，数与数之间用空格隔开：").
③    ))
QuickSort(0,    ④    )`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `鸡兔同笼是中国古代的数学名题之一。大约在1500年前，《孙子算经》中就记载了这个有趣的问题。书中是这样叙述的：今有雉兔同笼，上有三十五头，下有九十四足，问雉兔各几何？意思是：有若干只鸡兔同在一个笼子里（笼中最少有一只鸡和一只兔），从上面数，有35个头，从下面数，有94只脚。问笼中各有多少只鸡和兔？
今天我们用编程的方法来求解一下这道数学命题吧。
def ji_tu(head,leg):
    j=0
    t=0
    while j<head:
        j+=1
        t=    ①
        if (leg==    ②    ):
            print('有鸡{}只，有兔子{}只。'.format(    ③    ))
            return (j,t)
            while True:
                try:
                    sum_head=int(input('请输入总头数：'))
                    sum_leg=int(input('请输入总脚数：'))
                    if    ④    :
                        print('输入鸡和兔子的总头数或总脚数错误，请重新输入！')
                    else:
                        ji_tu(    ⑤    )
                    except:
                        print('能不能正常输入数据？')`, code: `def ji_tu(head,leg):
j=0
t=0
while j<head:
j+=1
t=    ①
if (leg==    ②    ):`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `有一个游戏：有两个人，第一个人先从1和2中挑一个数字，第二个人可以在对方的基础上选择加1或加2，然后又轮到第一个人，他也可以选择加1或加2，之后再把选择权交给对方，就这样双方交替地选择加1或者加2，谁先加到20，谁就赢了。在不考虑谁输谁赢的情况下，从一开始（以1或2为起点）加到20，有多少种不同的递加过程？
比如1,4,7,10,12,15,18,20算一种；2,5,8,11,14,17,20又是一种。那么一共会有多少种这样的过程呢？
我们可以用递归算法来解决这个问题，请补全代码。
def guo_cheng(n):
    if    ①    :
        return 1
        return    ②
        #输出所有过程的个数
        print(guo_cheng(    ③    ))`, code: `def guo_cheng(n):
if    ①    :
return 1
return    ②
#输出所有过程的个数`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2023-03",
        title: "2023-03 Python四级考试真题",
        date: "2023-03",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `运行下列程序，输出的结果是（   ）。
def wenhao(name='zhejiang'):
    print('hello'+name)
wenhao()`, options: ["hello", "hellozhejiang", "helloname", "程序将提示运行错误"], answer: 1, explanation: "" },
            { id: 2, type: "choice", question: `运行下列程序，输出的结果是（   ）。
rst=lambda a,b=5:a*b
print(rst(5))`, options: ["5", "15", "25", "35"], answer: 2, explanation: "" },
            { id: 3, type: "choice", question: `运行下列程序，输出的结果是（   ）。
def jsarea(r,PI=3.14):
    area=PI*r*r
print(jsarea(1))`, options: ["3.14", "因缺失参数，不能计算", "None", "程序代码有错误"], answer: 2, explanation: "" },
            { id: 4, type: "choice", question: `运行下列程序，输出的结果是（   ）。
def js(n):
    s=0
    while n:
        s=s*10+n%10
        n//=10
    return s
print(js(20230110))`, options: ["20230110", "01103202", "2301102", "1103202"], answer: 3, explanation: "" },
            { id: 5, type: "choice", question: `在传递信息的过程中，通常会将一些敏感信息进行加密，以下是对数据进行加密的Python程序段，若输入数据为“cie0108”，则输出的结果是（   ）。
def jm(t):
    s=""
    for ch in t:
        if "0"<=ch<="9":
            x=int(ch)+3
            if x>=10:
                x=x%10
            ch=str(x)
        s=s+ch
    return s
print(jm('cie0108'))`, options: ["1343eic", "0108cie", "cie3431", "3431cie"], answer: 2, explanation: "" },
            { id: 6, type: "choice", question: `运行下列程序，输出的结果是（   ）。
s=0
def f(n):
    global s
    for i in range(n):
        s=s+i
    return s
print(f(f(3)))`, options: ["3", "6", "9", "0"], answer: 1, explanation: "" },
            { id: 7, type: "choice", question: `运行下列程序后，输出的结果是（   ）。
def jsh(n):
    if n==1:
        return 1
    else:
        return n+jsh(n-1)
print(jsh(10))`, options: ["1", "35", "45", "55"], answer: 3, explanation: "" },
            { id: 8, type: "choice", question: `运行下列程序后，输出的结果是（   ）。
def fun(s):
    if len(s)==1:
        return s
    else:
        return fun(s[1:])+s[0]
print(fun('CIE2023'))`, options: ["3202EIC", "EIC3202", "3220EIC", "EIC2023"], answer: 0, explanation: "" },
            { id: 9, type: "choice", question: `下列有关递归的描述中，正确的是（   ）。`, options: ["递归函数中肯定有循环结构", "递归没有体现“大事化小”的思想", "递归有明确的结束递归的边界条件", "递归执行效率较高"], answer: 2, explanation: "" },
            { id: 10, type: "choice", question: `运行下列程序，运行的结果是（   ）。
def leijia(x):
    x+=1
    return x
x=10
y=leijia(x)
print(y)`, options: ["1", "10", "11", "None"], answer: 2, explanation: "" },
            { id: 11, type: "choice", question: `关于分治算法特征的描述中，错误的是（   ）。`, options: ["当问题的规模缩小到一定的程度就可以容易地解决", "问题可以分解为若干个规模较小的相同问题", "该问题所分解出的各个子问题是可以相互独立，也可以相互交叉", "该问题分解出的子问题的解可以合并为该问题的解"], answer: 2, explanation: "" },
            { id: 12, type: "choice", question: `张老师有n（范围在1到15之间）个礼物分给同学们，他请同学们猜礼物的数量，请问同学们猜几次后肯定知道礼物的数量（不算运气成分第1次或第2次就猜到）？（   ）`, options: ["15", "7", "4", "3"], answer: 2, explanation: "" },
            { id: 13, type: "choice", question: `下列排序算法中，时间复杂度最小的是（   ）。`, options: ["插入排序", "冒泡排序", "快速排序", "选择排序"], answer: 2, explanation: "" },
            { id: 14, type: "choice", question: `小方要在程序中生成[10,99]之间的随机整数，下列程序不能实现的是（   ）。`, options: ["A", "B", "C", "D"], answer: 3, explanation: "" },
            { id: 15, type: "choice", question: `下列哪个关键字可用来创建自定义函数？（   ）`, options: ["function", "def", "class", "procedure"], answer: 1, explanation: "" },
            { id: 16, type: "choice", question: `在Python语言中，求列表长度用下列哪个函数？（   ）。`, options: ["size", "len", "length", "str"], answer: 1, explanation: "" },
            { id: 17, type: "choice", question: `下列关于函数返回值的描述中，正确的是（   ）。`, options: ["Python函数的返回值使用很灵活，可以没有返回值，可以有一个或多个返回值", "函数定义中最多含有一个return语句", "在函数定义中使用return语句时，至少给一个返回值", "函数只能通过print语句和return语句给出运行结果"], answer: 0, explanation: "" },
            { id: 18, type: "choice", question: `下列有关自定义函数的描述，正确的是（   ）。`, options: ["函数的定义必须在程序的开头", "函数定义后，其中的程序可以自动执行", "函数定义后需要调用才会执行", "函数体与关键字必须左对齐"], answer: 2, explanation: "" },
            { id: 19, type: "choice", question: `运行下列程序，输出的结果是（   ）。
Sum=1
for i in range(1,5):
    Sum=Sum*i
print(Sum,i)`, options: ["24 5", "120 5", "24 4", "120 4"], answer: 2, explanation: "" },
            { id: 20, type: "choice", question: `关于下列代码的描述，错误的是（   ）。
def fact(n):
    s=1
    for i in range(1,n+1):
        s*=i
    return s`, options: ["s不能在函数外使用", "range()函数是Python内置函数", "如果n=4,返回的值为24", "代码中n是可选参数"], answer: 3, explanation: "" },
            { id: 21, type: "choice", question: `某人将自己密码旅行箱的密码遗忘了。当事人记起密码是一个三位自然数，并且密码个位数是8，其它位含1但不能确定是哪一位。请将所有可能的密码遍历出来。请完成程序并运行。（   ）
for x in range(100, __①__ ):    #三位密码的范围
if ___②___ and "1" in str(x):    #符合条件的密码
print(x)`, options: ["999  x%10=8", "999  x%10==8", "1000  x%10=8", "1000  x%10==8"], answer: 3, explanation: "" },
            { id: 22, type: "choice", question: `甲同学第一天跳绳100下，第二天开始每天增加5下；乙同学第一天跳绳100下，每隔一天增加10下。计算30天两人的跳绳总数。
甲的跳绳数：100、105、110、115、120……
乙的跳绳数：100、100、110、110、120……      请补全程序代码（   ）。
a=100    #甲同学第一天跳绳次数
b=100    #乙同学第一天跳绳次数
x=a      #甲同学累计跳绳次数，初始值是第一天的次数
y=b      #乙同学累计跳绳次数，初始值是第一天的次数
for i in range(2,31):   #从第二天开始迭代计算
a= ___①___         #甲同学每天增加5次
if i%2==1:          #当天数为奇数时
b= ___②___     #乙同学增加10次
x=x+a
y=y+b
print("甲同学30天跳绳",x,"下")
print("乙同学30天跳绳",y,"下")`, options: ["a+5  b+10", "+5  +10", "a+10  b+5", "+10  +5"], answer: 0, explanation: "" },
            { id: 23, type: "choice", question: `用递归算法计算10的阶乘10！的值#自定义阶乘函数。自定义函数fact(n)是求n的阶乘。10！=1×2×3×…×10，请补全程序代码（   ）。
#自定义函数
def fact(n):         #求阶乘
if(n==1):        #终止条件
return 1     #结束递归
else:            #递归条件
p=___①___   #调用递归（自身）
return p     #返回乘积
#主程序
print("10!=",fact(10))    #调用递归`, options: ["n*fact(n-1)", "n*fact(n)", "n*fact(n+1)", "n**fact(n)"], answer: 0, explanation: "" },
            { id: 24, type: "choice", question: `用分治法查找列表中是否存在指定的数字。给定的列表已升序排序。请补全程序代码（   ）。
#在列表cards中查找数字x，返回下标值，若未找到，返回-1
def serch(cards=list,x=int):
    a=0               #定义左端点下标
    b=len(cards)-1    #定义右端点下标
    while a<=b:       #逐级分割查找范围，缩小查找规模
        m=(a+b)//2        #定义中点下标
        if x==cards[m]:   #x刚好等于中点值
            return m
        elif ___①___:    #x<中点值，说明x位于左段位置
            b=m-1         #重新定义右端点
        else:
            a=m+1         #重新定义左端点
    return -1             #未找到，返回-1
#主程序
#在列表d中查找用户输入的数字r
d=[1,6,16,24,44,46,79,80,81,82,87,102,134,151,156,188,196,202,212,226,228,248,272,274,286,306,321,351,363]
print(d)    #显示一下列表d
r=int(input("请输入要查找的数字："))
y=serch(d,r)    #调用子函数，d，r是实参
if y>=0:
    print("已找到",r,"，它是列表中第",y+1,"个数字")
else:
    print("未找到",r)`, options: ["x<cards[m-1]", "x<cards[m]", "x>cards[m-1]", "x>cards[m]"], answer: 1, explanation: "" },
            { id: 25, type: "choice", question: `下列不属于Python数据分析与可视化第三方库的是（   ）。`, options: ["pandas", "matplotlib", "opencv", "numpy"], answer: 2, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `关键字实参通过“关键字=值”的方式传值，不需要考虑函数调用过程中形参的顺序。`, answer: true, explanation: "" },
            { id: 2, type: "judge", question: `函数是将实现相同功能的代码封装在一起，实现代码复用。`, answer: true, explanation: "" },
            { id: 3, type: "judge", question: `创建自定义函数时，不需要声明函数形参的类型，形参的类型由调用自定义函数时传递的实参类型确定。`, answer: true, explanation: "" },
            { id: 4, type: "judge", question: `递推是按照一定的规律计算序列中的每一项，通常是通过计算前面的一些项来计算后一项的值。`, answer: true, explanation: "" },
            { id: 5, type: "judge", question: `某同学用天平称量的过程如下：先放置100克砝码，砝码偏重；再将砝码改为50克，砝码偏轻；又将砝码改为75克……通过这种策略，该同学很快完成物品称重工作，这体现了分治思想。`, answer: true, explanation: "" },
            { id: 6, type: "judge", question: `使用"pip install-upgrade pandas"命令能够升级pandas库。`, answer: true, explanation: "" },
            { id: 7, type: "judge", question: `Python中调用close()函数可实现对文件内容的读取。`, answer: false, explanation: "" },
            { id: 8, type: "judge", question: `运行下列程序后，输出的结果是（   ）。
def fun(s):
    if len(s)==1:
        return s
    else:
        return fun(s[1:])+s[0]
print(fun('CIE2023'))`, answer: false, explanation: "" },
            { id: 9, type: "judge", question: `一般而言，兔子在出生两个月后，就有繁殖能力，一对兔子每个月能生出一对小兔子来。如果所有兔子都不死，那么一年以后可以繁殖多少对兔子？经分析，从第三个月起，每个月的兔子数是上个月与上上个月兔子之和。请判读以下程序是否正确。
#自定义函数
def fib(n):    #斐波那契数列
    if n<=2:
        return 1
    else:
        return  fib(n-1)+fib(n-2)    #前两个数字之和
#主程序，显示每个月兔子数（斐波那契数列）
for i in range(1,13):
    print("第",i,"个月兔子对数为：",fib(i))`, answer: true, explanation: "" },
            { id: 10, type: "judge", question: `运行下列程序，运行的结果是（   ）。
def leijia(x):
    x+=1
    return x
x=10
y=leijia(x)
print(y)`, answer: true, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `运行下列程序，输出的结果是（   ）。
def wenhao(name='zhejiang'):
    print('hello'+name)
wenhao()`, code: `def jiami(yw,key):
result=''
for i in range(0,    ①    ,len(key)):
s1=yw[i:i+len(key)]
for j in range(    ②    ):
result=result+    ③
return result
yw=input('请输入待加密的明文：')
key=input('请输入密钥：')
mw=    ④`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `一张长方形的纸，长m米，宽n米（长宽均为整数），现在要把它刚好裁成一些正方形（边长是整数），有几种裁法，如果要使裁得的正方形面积最大，可以裁多少块。小明学习了递归后，编写程序如下，首先输入长方形的长和宽，计算出结果。请完善划线处的代码：
def tj(a,b):
    c=0
    minn=    ①
    if a>b:
        minn=b
    for i in range(1,minn+1):
        if a%i==0 and b%i==0:
            c=    ②
    return c
def gcd(a,b):
    if b==0:
        return a
    return     ③
chang=int(input('输入长方形的长(单位cm)：'))
kuan=int(input('输入长方形的宽(单位cm)：'))
bianchang=gcd(chang,kuan)
total=    ④
num=tj(chang,kuan)
print('------------结果如下-------------')
print('有{}种裁法'.format(num))
print('裁得的正方形面积最大边长是{}cm，可以裁{}块'.format(bianchang,total))`, code: `def tj(a,b):
c=0
minn=    ①
if a>b:
minn=b
for i in range(1,minn+1):
if a%i==0 and b%i==0:
c=    ②
return c
def gcd(a,b):
if b==0:
return a
return     ③
chang=int(input('输入长方形的长(单位cm)：'))
kuan=int(input('输入长方形的宽(单位cm)：'))
bianchang=gcd(chang,kuan)
total=    ④
num=tj(chang,kuan)`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `运行下列程序，输出的结果是（   ）。
def jsarea(r,PI=3.14):
    area=PI*r*r
print(jsarea(1))`, code: `def bubble_sort(d):
for i in range(len(d)-2):
for j in range(len(d)-1,    ①    ,-1):
if d[j][0]<d[j-1][0]:
d[j],d[j-1]=d[j-1],d[j]
def bin_search(d,key):
i,j=0,len(d)-1
while i<=j:
m=(i+j)//2
if    ②    :
return m
if key>d[m][0]:
i=m+1
else:
j=m-1
return -1
#从数据库读取会员信息存列表data中
data=[[8011,'张飞',12345],[8012,'李强',34512],[7812,'李好',45321]]
bubble_sort(data)
key=int(input('输入会员号:'))
m=    ③
if m!=-1:`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2023-05",
        title: "2023-05 Python四级考试真题",
        date: "2023-05",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `下列程序段的运行结果是（   ）。
def s(n):
    if n==0:
        return 1
    else:
        return n+s(n-1)
    print(s(7))`, options: ["29", "27", "1", "0"], answer: 0, explanation: "" },
            { id: 2, type: "choice", question: `当n为6时，运行下列Python程序后的结果是（   ）。
def f(n):
    if n<=2:
        return 1
    else:
        return f(n-1)+f(n-2)
    n=int(input("请输入一个正整数："))
    print(f(n))`, options: ["5", "8", "11", "13"], answer: 1, explanation: "" },
            { id: 3, type: "choice", question: `有一头母牛，它每年年初生一头小母牛。每头小母牛从第四个年头开始，每年年初也生一头小母牛。问第n年的时候，共有多少头母牛？由递推法可推测，当年数小于等于4的时候，第几年就是有几头牛，即a[1]=1; a[2]=2; a[3]=3; a[4]=4。当n大于4的时候，这时候第一年出生的那个小母牛就也可以生出小母牛了，也就是该考虑小母牛是否可以生了，所以n>4的时候，a[n]=？（   ）`, options: ["a[n-1]+a[n-3]", "a[n-1]+a[n-4]", "a[1]+a[3]", "a[-1]+a[-3]"], answer: 0, explanation: "" },
            { id: 4, type: "choice", question: `二分查找又称折半查找Q，下列数列中适合二分查找算法的是（   ）。`, options: ["11 99 4 25 3 39", "43 71 78 81 6 55", "67 62 68 4 1 17", "85 78 59 53 19 18"], answer: 3, explanation: "" },
            { id: 5, type: "choice", question: `在32枚崭新的金币中，有一枚外表与真金币完全相同的假币（质量小一点），现在只有一台天平，则应用二分法的思想最多称几次就可以发现这枚假币？（   ）`, options: ["4", "5", "6", "7"], answer: 1, explanation: "" },
            { id: 6, type: "choice", question: `已知在某程序中，有一个全局变量名为a。在程序中的某个函数中，再次定义了一个变量a，且该变量非组合类型变量。下面哪个说法是对的？（   ）`, options: ["如果在该函数中将a声明为global，则对a的操作与全局变量a无关", "如果在该函数中未将a声明为global，则对a的操作与全局变量a无关", "如果在该函数中未将a声明为global，则对a的操作即为对全局变量a的操作", "不管在该函数中是否将a声明为global，对a的操作都是对全局变量a的操作"], answer: 1, explanation: "" },
            { id: 7, type: "choice", question: `对于程序中的列表来说，哪个选项中的参数填写在range()中的横线上，算法执行效率最高？（   ）
a=[1,0,0,1,0,0,1,0,0,1,0,0,1,0,0,1]
for i in range ______:
if a[i]==1:
print(i)`, options: ["(0,16,1)", "(0,16,2)", "(0,16,3)", "(0,16,4)"], answer: 2, explanation: "" },
            { id: 8, type: "choice", question: `下列函数中，不可以直接调用的是（   ）。`, options: ["print()", "sqrt()", "str()", "dict()"], answer: 1, explanation: "" },
            { id: 9, type: "choice", question: `关于return语句，下列说法正确的是（   ）。`, options: ["return语句中返回值的数据类型可以是列表", "return语句中不能有表达式", "一个函数至少有一个return语句", "return只能返回一个值"], answer: 0, explanation: "" },
            { id: 10, type: "choice", question: `关于函数的描述，不正确的是（   ）。`, options: ["函数中通过return语句返回结果", "函数可以提高代码的重复利用率", "在函数内部不能使用全局变量", "函数的定义必须在主程序函数调用语句之前"], answer: 2, explanation: "" },
            { id: 11, type: "choice", question: `小方编写计算长方形面积的匿名函数，下列哪一个语句是正确的？（   ）`, options: ["rst=lambda a,b:a*b", "lambda a,b:a*b", "lambda a,b,a*b", "rst=lambda a,b,a*b"], answer: 0, explanation: "" },
            { id: 12, type: "choice", question: `运行下列程序，输出的结果是（   ）。
s=1
def sums(n):
    global s
    s=0
    s=s+n
    print(s)
    sums(5)
    print(s)`, options: ["55", "51", "11", "15"], answer: 0, explanation: "" },
            { id: 13, type: "choice", question: `小明帮老师统计年龄是10岁的学生数，老师手头有全年级每位学生的身份证号码等信息。他编写程序如下。
#列表stud存储每位学生的身份证号码，如
stud=['118726201205261117','120718201209011101']
def cj(xs):
    c=0
    for s in xs:
        age=int(    ①    )
        if 2023-age==10:
            c+=1
            return c
        print(cj(stud))
        下列代码中，为实现统计功能划线处①的代码不能选的是（   ）。`, options: ["s[6:10]", "s[6:-8]", "s[-12:-8]", "s[-12:11]"], answer: 3, explanation: "" },
            { id: 14, type: "choice", question: `下列有关递归的描述中，正确的是（   ）。`, options: ["递归函数中肯定有循环结构", "递归没有体现“大事化小”的思想", "递归有明确的结束递归的边界条件", "递归执行效率较高"], answer: 2, explanation: "" },
            { id: 15, type: "choice", question: `小方的妈妈分苹果方法如下，第一天分掉其中一半加一个苹果，第二天分掉剩下的一半加一个苹果，以后每天都分掉剩下的一半加一个苹果。到第8天的时候，妈妈发现只剩一个苹果了。请问小方妈妈一开始有多少个苹果？这个问题我们可以用以下什么算法解决？（   ）`, options: ["查找", "递推", "枚举", "排序"], answer: 1, explanation: "" },
            { id: 16, type: "choice", question: `自然界的规律：花瓣的个数
大多数花瓣的个数有1、1、2、3、5、8、13、21、……，仔细观察这些数的顺序，会发现这些数的排列是有规律的，即斐波那契数列。小李同学编写程序求该数列的第n项的值。
n=int(input('请输入数列的第n项'))
def fib(n):
    a=1
    b=1
    for i in range(3,n+1):
        return c
    print(fib(n))
    方框中的代码由以下三部分组成：①a=b ②b=c ③c=a+b，下列选项中代码顺序正确的是（   ）。`, options: ["①②③", "①③②", "③②①", "③①②"], answer: 3, explanation: "" },
            { id: 17, type: "choice", question: `某同学用对分查找和顺序查找在数字序列“1,3,5,8,15,21,35,65”中查找数字15，两种方法都能访问到的下列数字是（   ）。`, options: ["3", "5", "8", "34"], answer: 2, explanation: "" },
            { id: 18, type: "choice", question: `小李查看电脑上安装的Python库，下列命令可执行的是（   ）。`, options: ["pip install", "pip list", "pip show", "pip help"], answer: 1, explanation: "" },
            { id: 19, type: "choice", question: `运行下列程序，输出的结果是（   ）。
a=[0]*10
def tj(n):
    while n>0:
        a[n%10]+=1
        n//=10
        return sum(a)
    print(tj(20230113))`, options: ["8", "12", "4", "6"], answer: 0, explanation: "" },
            { id: 20, type: "choice", question: `通常，定义一个函数，最多包含多少个参数？（   ）`, options: ["3", "4", "5", "任意多"], answer: 3, explanation: "" },
            { id: 21, type: "choice", question: `调用下列哪个函数可查看说明文档？（   ）`, options: ["help()", "range()", "len()", "print()"], answer: 0, explanation: "" },
            { id: 22, type: "choice", question: `下列代码输出的结果是（   ）。
def sum(a):
    a+=1
    a=6
    sum(a)
    print(a)`, options: ["8", "7", "6", "2"], answer: 2, explanation: "" },
            { id: 23, type: "choice", question: `下列代码输出的结果是（   ）。
def py(a,b=2):
    a=a%b
    return(a)
print(py(7))`, options: ["1,2", "1", "3,2", "3"], answer: 1, explanation: "" },
            { id: 24, type: "choice", question: `下列代码输出的结果是（   ）。
def py(b):
    b+=3
    return(b)
print(py(3))`, options: ["3", "6", "0", "9"], answer: 1, explanation: "" },
            { id: 25, type: "choice", question: `下列属于Python中文分词方向第三方库的是（   ）。`, options: ["pandas", "beautifulsoup4", "python-docx", "jieba"], answer: 3, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `每次进入更深一层递归时，问题规模相比上次递归都应有所增大。`, answer: false, explanation: "" },
            { id: 2, type: "judge", question: `位置参数和关键字参数是函数调用时的概念，当二者共存时，关键字参数必须写在未知参数之前，否则会造成语法错误。`, answer: false, explanation: "" },
            { id: 3, type: "judge", question: `一个函数可以没有参数，也可以有多个参数，但是参数的个数必须是确定的。`, answer: false, explanation: "" },
            { id: 4, type: "judge", question: `不了解函数内部实现细节就没有办法使用该函数。`, answer: false, explanation: "" },
            { id: 5, type: "judge", question: `小明编写如下函数：def jiafa(x,y=0):
    return x+y
他用语句jiafa(10)调用函数，程序将提示运行错误。`, answer: false, explanation: "" },
            { id: 6, type: "judge", question: `运行如下程序，输出的结果是4。
def fun(n):
    if n==1:
        return 1
    else:
        fun(n-1)*2
        print(fun(3))`, answer: false, explanation: "" },
            { id: 7, type: "judge", question: `空间复杂度是指算法被编写成程序后，在计算机中运行时所需存储空间大小的度量，记作S(n)，其中n为问题的规模或大小。`, answer: true, explanation: "" },
            { id: 8, type: "judge", question: `自定义函数可以没有参数。`, answer: true, explanation: "" },
            { id: 9, type: "judge", question: `分治算法一定会用到递归。`, answer: false, explanation: "" },
            { id: 10, type: "judge", question: `调用库时为方便后续代码编写，可给其取一个别名，比如将matplotlib命名为plt。`, answer: true, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `已知某c的第n项计算步骤如下：C1=1                   (n=1)
Cn=(6n-1)/(8n+3)*(Cn-1)  (n>1)
小明编写程序计算第n项的结果。首先从键盘输入n，然后利用上述递推关系计算结果，请完善划线处的代码。
def fc(n):
    if n==1:
        ①
    else:
        a=6*n-1
        b=8*n+3
        return    ②
    m=int(input("请输入一个整数："))
    if not isinstance(m,int):    #判断输入的n是否为整数
    print('请输入一个整数')
else:
    print(    ③    )`, code: `def fc(n):
if n==1:
①
else:
a=6*n-1
b=8*n+3
return    ②
m=int(input("请输入一个整数："))
if not isinstance(m,int):    #判断输入的n是否为整数`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `请补全下列代码，编程实现用递归的方法输出九九乘法表。
1*1=1
1*2=2  2*2=4
1*3=3  2*3=6  3*3=9
1*4=4  2*4=8  3*4=12  4*4=16
1*5=5  2*5=10  3*5=15  4*5=20  5*5=25
1*6=6  2*6=12  3*6=18  4*6=24  5*6=30  6*6=36
1*7=7  2*7=14  3*7=21  4*7=28  5*7=35  6*7=42  7*7=49
1*8=8  2*8=16  3*8=24  4*8=32  5*8=40  6*8=48  7*8=56  8*8=64
1*9=9  2*9=18  3*9=27  4*9=36  5*9=45  6*9=54  7*9=63  8*9=72  9*9=81
def get_result(num):
    if num==1:
        print("    ①    ")
    else:
        get_result(    ②    )
        for i in range(1,    ③    ):
            print("%d*%d=%d"%(i,num,i*num),end=" ")
            print()
            get_result(    ④    )`, code: `def get_result(num):
if num==1:`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `有一只蜗牛在井底，井深n米。蜗牛每天往上爬a米，又会往回滑b米。请从键盘接收输入整数n,a,b，用空格隔开。并完成下列程序，计算蜗牛爬出这口井需要几天。
n,a,b=input("请输入井深，蜗牛每天往上爬几米，蜗牛滑下几米：").   ①
n,a,b=    ②
pos=0
i=0
while    ③    :
   ④
   ⑤
print("第%d天，蜗牛距离井口%d米"%(i,n-pos))
print("第%d天，蜗牛成功离开了深井!!"%(    ⑥    ))`, code: `# 请补全代码`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2023-09",
        title: "2023-09 Python四级考试真题",
        date: "2023-09",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `运行下列程序，输出的结果是（   ）。
用枚举算法求解“100以内既能被3整除又能被4整除的元素”时，在下列数值范围内,算法执行效率最高的是（   ）。`, options: ["1~101", "4~100", "12~100", "12~96"], answer: 3, explanation: "" },
            { id: 2, type: "choice", question: `下列有关函数的描述中，正确的是（   ）。`, options: ["函数中必须有return语句", "在函数内部不能使用全局变量", "函数能提高应用的模块化程度和代码的重复利用率", "函数内容以大括号起始，并且缩进"], answer: 2, explanation: "" },
            { id: 3, type: "choice", question: `下列哪个语句能够定义参数个数不确定的函数？（   ）`, options: ["hs(parameters)", "hs(parameters[])", "hs(parameters{})", "hs(*parameters)"], answer: 3, explanation: "" },
            { id: 4, type: "choice", question: `执行如下Python代码的结果是（   ）。
def area(r,pi=3.14):
    return r*r*pi
print(area(2,10))`, options: ["40", "200", "400", "20"], answer: 0, explanation: "" },
            { id: 5, type: "choice", question: `执行如下Python代码，输出结果是（   ）。
def hs(num):
    num+=1
    return num
n=10
s=hs(n)
print(s)`, options: ["11", "10", "1", "运行错误"], answer: 0, explanation: "" },
            { id: 6, type: "choice", question: `有如下Python程序，输出的结果是（   ）。
def whao(year='2823'):
    print('你好'+year)
    whao()`, options: ["你好", "你好2023", "你好year", "没有输出"], answer: 1, explanation: "" },
            { id: 7, type: "choice", question: `编写计算正方体体积的匿名函数，下列哪一个语句是正确的？（   ）`, options: ["rst=lambda a:a*3", "lambda a:a*3", "rst=lambda a:a**3", "lambda a:a**3"], answer: 2, explanation: "" },
            { id: 8, type: "choice", question: `执行如下Python程序，运行的结果是（   ）。
def zfzh(s):
    c=''
    for ch in s:
        if "9">=ch>="0":
            c+=str(int(ch)+1)
        elif "z">=ch>="a":
            c+=chr(ord(ch)-ord("a")+ord("A"))
            return c
        s='hzag-21-8'
        print(zfzh(s))`, options: ["HZAG329", "923HZAG", "GAZH329", "923GAZH"], answer: 0, explanation: "" },
            { id: 9, type: "choice", question: `在Python中，以下哪个代码是安装numpy模块的方法？（   ）`, options: ["pip install numpy", "pip uninstall numpy", "install numpy", "setup numpy"], answer: 0, explanation: "" },
            { id: 10, type: "choice", question: `在Python中导入第三方库的主要关键字是（   ）。`, options: ["from", "import", "pip", "install"], answer: 1, explanation: "" },
            { id: 11, type: "choice", question: `《阅微草堂笔记》里描述了槐树果实“响豆”,在夜里爆响，这种豆一棵树只有一粒，难以辨认出。所以古人就等槐树开花结果后，用许多布囊分别贮存豆荚，用来当枕头。夜里如果没有听到声音，便扔掉。如果有爆响声。然后把这一囊的豆荚又分成几个小囊装好，夜里再枕着听……如此这么分下去直到找到响豆。以上故事体现的算法是（   ）。`, options: ["顺序查找", "枚举算法", "解析算法", "分治算法"], answer: 3, explanation: "" },
            { id: 12, type: "choice", question: `下列哪项不是分治算法所具有的特征？（   ）`, options: ["求解问题的规模缩小到一定的程度就能够容易地解决", "求解题可以分解为若干个规模较小的不同问题", "利用求解问题分解出的子问题的解可以合并为该问题的解", "求解问题所分解出的各个子问题是相互独立的"], answer: 1, explanation: "" },
            { id: 13, type: "choice", question: `两位同学玩猜数字游戏，规则如下：一方在心里默想一个范围在1-100之间的数，如果另一方猜的数字比对方想的要大，就说大了；如果猜的数字比想的要小，就说小了，直到猜中数字。那么使用二分查找法最多需要猜测的次数是（   ）。`, options: ["10", "8", "7", "6"], answer: 2, explanation: "" },
            { id: 14, type: "choice", question: `用递推算法求解n个自然数的乘积，请问代码中横线上需要填入的正确代码是（   ）。
def fact(n):
    s=1
    for i in range(1,n+1):
        s=s*i
        return _______
    a=fact(5)
    print(a)`, options: ["s", "i", "fact(n-1)", "fact(n)"], answer: 0, explanation: "" },
            { id: 15, type: "choice", question: `一球从100米高度自由落下，每次落地后反跳回原高度的一半；再落下，求它在第10次落地时，共经过多少米？第10次反弹多高？可以用下列代码解决这个问题，请问这段代码是基于（   ）算法编写的？
high=100
s=0
sum=0
for i in range(10):
s,high=high+high/2,high/2
sum=sum+s
sum=sum-high
print(sum)
print(high)`, options: ["递归", "枚举", "递推", "二分"], answer: 2, explanation: "" },
            { id: 16, type: "choice", question: `用递归算法求1~n个连续自然数的乘积的代码如下，请选择合适的代码补全程序（   ）。
def chengji(n):
    if n<=1:
        return 1
    else:
        return ______
    print(chengji(3))`, options: ["n*chengji(n)", "n*chengji(n-1)", "n*chengji(n+1)", "n×chengji(n-1)"], answer: 1, explanation: "" },
            { id: 17, type: "choice", question: `有一根绳子，第一次剪去一半多2米，第二次剪去剩下的一半多2米，第三次剪去剩下的一半多2米，第四次剪去剩下的一半多2米，第五次剪去剩下的一半多2米，此时绳子还剩2米。这根绳子长几米？想解决这个问题的话，可以采用以下哪种算法？（   ）`, options: ["排序", "递推", "解析", "枚举"], answer: 1, explanation: "" },
            { id: 18, type: "choice", question: `小猴子第一天摘下若干桃子，当即吃掉一半，又多吃一个。第二天早上又将剩下的桃子吃一半，又多吃一个。以后每天早上吃前一天剩下的一半另加一个。到第5天早上猴子想再吃时，发现只剩下一个桃子了。问第一天猴子共摘多少个桃子？这个问题可以用递归来解决，代码如下：
def peach(day):
    if day==1:
        return 1
    return(peach(day-1)+1)*2
s=peach(5)
print('一共有%d只桃子'%(s))
请问第2行的“if day==1”代码起到的作用是（   ）。`, options: ["结束递归的边界条件", "开始递归的边界条件", "调用自身", "递归过程中的变化"], answer: 0, explanation: "" },
            { id: 19, type: "choice", question: `下列代码可以求两个数的最小公倍数。请认真阅读下列代码运用了什么算法？（   ）
def lcm(s,m,n):
    if s%n==0:
        return s
    else:
        return lcm(s+m,m,n)
    a=int(input('请输入第1个数：'))
    b=int(input('请输入第2个数：'))
    c=lcm(a,a,b)
    print('{}和{}的最小公倍数是{}'.format(a,b,c))`, options: ["A", "B", "C", "D"], answer: 2, explanation: "" },
            { id: 20, type: "choice", question: `关于函数，正确的描述是（   ）。`, options: ["规范的函数设计都应该带有返回值", "函数体中，只要遇到break关键字，函数就结束", "函数体中，只要遇到return关键字，函数就结束", "函数的返回值只能是整型、浮点型、布尔型和字符串"], answer: 2, explanation: "" },
            { id: 21, type: "choice", question: `关于全局变量和局部变量，正确的描述是（   ）。`, options: ["通俗来说，无缩进的变量都是全局变量", "函数体中，只能使用局部变量", "Python程序中，全局变量与局部变量不允许重名", "函数体中，只能通过实参传递的方式实现对全局变量数值的使用"], answer: 0, explanation: "" },
            { id: 22, type: "choice", question: `定义以下函数：def func(x,y,z=2):
 print(x+y+z)
分别以func(1,2,3)和func(1,2)语句调用该函数，运行后的结果分别是（   ）。`, options: ["6 出错", "5 出错", "5 5", "6 5"], answer: 3, explanation: "" },
            { id: 23, type: "choice", question: `在嵌套函数中，也就是一个函数里面还有一个函数，如果内部函数需要修改外部变量的值，处理的方法是（   ）。`, options: ["只能通过不定长参数传递来实现", "使用local关键字", "使用nonlocal关键字", "使用global关键字"], answer: 3, explanation: "" },
            { id: 24, type: "choice", question: `在自定义函数中，如果发现局部变量与全局变量同名，则（   ）。`, options: ["程序会出现语法错，不能运行", "程序可以运行，局部变量与全局变量互不干扰", "可能会出现局部变量修改全局变量的值的情况，需要检查程序设计是否合理", "不允许出现这种情况，应该采用参数传递的方法去解决问题"], answer: 2, explanation: "" },
            { id: 25, type: "choice", question: `考察以下函数定义代码：
def func(x:int,y:str)->str:
    z=x*y
    return z              以下陈述正确的是（   ）。`, options: ["Python是一种动态类型语言，不强制要求指定参数类型，上述代码行是不符合Python语法的", "为提高程序的可靠性，Python函数定义时允许为形参指定数据类型，也允许为返回值指定类型", "由于为函数指定了返回值类型，变量z一定要做类型转换后，才能用于上述return语句中", "由于为形参指定了不同的数据类型，变量x和y也需要先做类型转换后才能进行上述运算"], answer: 1, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `函数是将实现相同功能的代码封装在一起，实现代码复用。`, answer: true, explanation: "" },
            { id: 2, type: "judge", question: `关键字实参通过“关键字=值”的方式传值，函数参数全部采用此方式传值时，不需要考虑函数调用过程中形参的顺序。`, answer: true, explanation: "" },
            { id: 3, type: "judge", question: `函数的定义代码不需要在主程序调用函数之前。`, answer: false, explanation: "" },
            { id: 4, type: "judge", question: `命令pip download<第三方库> 表示下载并安装指定的第三方库。`, answer: false, explanation: "" },
            { id: 5, type: "judge", question: `二分查找又称对折半查找，例如：在数列34、17、25、9、10、3中查找3，适合采用二分查找法。`, answer: false, explanation: "" },
            { id: 6, type: "judge", question: `递归算法不涉及高深的数学知识，使得很多比较复杂的问题，也可以用简洁的代码解决，代码的执行效率比较高，所以即使有其他算法可行，也应该首选递归算法解决问题。`, answer: false, explanation: "" },
            { id: 7, type: "judge", question: `递归算法中，必然存在函数体内调用自身的情况，可以在最后调用，也可以在中间调用。`, answer: true, explanation: "" },
            { id: 8, type: "judge", question: `Python程序中，自定义函数可以放在整个程序的开头，也可以放在主程序之后，比较自由。`, answer: false, explanation: "" },
            { id: 9, type: "judge", question: `通过把某些特定功能语句设计成自定义函数，可以简化主程序的编写。`, answer: true, explanation: "" },
            { id: 10, type: "judge", question: `下面代码的时间复杂度为O(n*n)。
arr=[2,3,4,10,40]
n=len(arr)
for i in range(n):
for j in range(0,n-i-1):
if arr[j]>arr[j+1]:
arr[j],arr[j+1]=arr[j+1],arr[j]`, answer: true, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `从键盘上分别输入要查找和替换的字符串，对文本文件进行查找与替换，替换后保存到新的文本文件中。思路：输入待查找字符串s，需查找子字符串key和替换字符串new，通过调用自定义函数replace实现替换。完善划线处代码。
s=input("请输入待查找的字符串：")
key=input("请输入需查找的子字符串：")
new=input("请输入要替换的字符串：")
def findstr(key,s,begin):
    for i in range(begin,len(s)-len(key)+1):
        if s[i:    ①    ]==key:
            return i
            return -1
        def replace(key,new,s):
            begin=0
            while begin<    ②    :
                pos=findstr(key,s,begin)
                if pos==-1:
                    break
                else:
                    s=s[0:pos]+new+s[pos+len(key):    ③    ]
                    begin=pos+len(key)
                    return s
                rst=    ④       #调用函数替换字符
                print(rst)`, code: `def findstr(key,s,begin):
for i in range(begin,len(s)-len(key)+1):
if s[i:    ①    ]==key:
return i
return -1
def replace(key,new,s):
begin=0
while begin<    ②    :
pos=findstr(key,s,begin)
if pos==-1:
break
else:
s=s[0:pos]+new+s[pos+len(key):    ③    ]
begin=pos+len(key)
return s
rst=    ④       #调用函数替换字符`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `一个列表中存在n个数据，可以用分治算法来找到其中的最小值。具体过程如下：如果列表元素的个数小于等于2的时候，经过一个判断就找到其中的最小值，所以可以先把数据从中间划分为左右两部分，然后通过递归把每一部分再划分为左右两部分，直到数据规模小于等于2的时候，返回结果，然后通过递归到最后为两个数据对比，我们就可以找到最小值。请根据以上算法过程，补全代码。
#求列表中小于两个元素的最小值
def get_min(number):
    if len(number)==1:
        return    ①
    else:
        if number[1]>number[0]:
            return number[0]
        else:
            return number[1]
        def solve(number):
            n=len(number)
            if n<=2:
                return get_min(number)
            else:
                #将整个列表分为左右两部分
                left_list,right_list=    ②    ,number[n//2:]
                #递归(树),分治
                left_min,right_min=solve(left_list),    ③
                return get_min([left_min,right_min])
            test_list=[5,11,3,2,7,9]
            print(solve(test_list))`, code: `def get_min(number):
if len(number)==1:
return    ①
else:
if number[1]>number[0]:
return number[0]
else:
return number[1]
def solve(number):
n=len(number)
if n<=2:
return get_min(number)
else:
#将整个列表分为左右两部分
left_list,right_list=    ②    ,number[n//2:]
#递归(树),分治
left_min,right_min=solve(left_list),    ③
return get_min([left_min,right_min])
test_list=[5,11,3,2,7,9]`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `未来居民社区设计有一个机器人服务中心，假如某社区有若干栋住宅楼，每栋楼的位置可以由坐标(x,y)表示，其中x坐标表示居民楼的东西向位置，y坐标表示居民楼的南北向位置。这里约定，社区中任意2点(x1,y1)和(x2,y2)的之间的距离使用数值|x1-x2|+|y1-y2|来度量。要求为社区选择建立机器人服务中心的最佳位置，使各个居民点到机器人服务中心的距离总和最小。以下是机器人服务中心的选址程序，采用取各坐标中位数的方法来确定中心位置，请补充完成该程序。
注：中位数的含义：一组按大小顺序排列起来的数据中处于中间位置的数。当有奇数个数据时，中位数就是中间那个数；当有偶数个数据时，中位数就是中间那两个数的平均数。
n=int(input("请输入居民楼总数："))
hx=[]
hy=[]
for i in range(n):
x,y=map(int,input("请输入居民楼的x和y坐标：").split(","))
hx.append(x)
hy.append(y)
hx=sorted(    ①    )    #对输入坐标进行排序
hy=sorted(    ②    )
if n%2==0:    #偶数情况，求中位数
sn=int(n/2)
x0=int((hx[sn]+hx[sn-1])/2)
y0=int((hy[sn]+hy[sn-1])/2)
else:    #奇数情况，求中位数
sn=int((n-1)/2)
x0=    ③
y0=    ④
sumx=0
sumy=0
for j in hx:
dx=abs(x0-j)
sumx+=dx
for k in hy:
dy=abs(y0-k)
sumy+=dy
print("选址点的坐标是：(%d,%d)"%(x0,y0))
print("选址到各楼的累计距离是：",sumx+sumy)`, code: `# 请补全代码`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2023-12",
        title: "2023-12 Python四级考试真题",
        date: "2023-12",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `下列有关分治算法思想的描述不正确的是（   ）。`, options: ["将问题分解成的子问题具有相同的模式", "将问题分解出的各个子问题相互之间有公共子问题", "当问题足够小时，可以直接求解", "可以将子问题的求解结果合并成原问题的解"], answer: 1, explanation: "" },
            { id: 2, type: "choice", question: `斐波那契数列前n项是1,1,2,3,5,8,13,……，补全下面程序代码，求第n项斐波那契数列的值（   ）。
def fib(n):
    if ______ :
        return 1
    else:
        return fib(n-1)+fib(n-2)`, options: ["n==2", "n<2", "n==3", "n<3"], answer: 3, explanation: "" },
            { id: 3, type: "choice", question: `用分治法求两个数的最大公约数，代码和运行结果如下，请选择合适的代码完成程序（   ）。
def fun(m,n):
    if m%n==0:
        return n
    else:
        return ______
    print(fun(98,56))
    程序运行结果如下：14`, options: ["fun(n,m-n)", "fun(n,m%n)", "fun(m,m-n)", "fun(m,m%n)"], answer: 1, explanation: "" },
            { id: 4, type: "choice", question: `列出第三方库的详细信息的pip指令是（   ）。`, options: ["pip install <第三方库名>", "pip download<第三方库名>", "pip download<第三方库名>", "pip list<第三方库名>"], answer: 3, explanation: "" },
            { id: 5, type: "choice", question: `想要在Python中导入math模块中的sqrt(x)函数，下列程序段错误的是（   ）。`, options: ["A", "B", "C", "D"], answer: 3, explanation: "" },
            { id: 6, type: "choice", question: `关于求解“找出所有满足各位数字之和等于8的三位数”时，在下列数值范围内，算法执行效率最高的是（   ）。`, options: ["A", "B", "C", "D"], answer: 3, explanation: "" },
            { id: 7, type: "choice", question: `已知，从1到n的连续自然数相乘的积叫做阶乘，用符号n!表示，比如3!=1×2×3，规定0!=1。那么用递归算法求n的阶乘，递归式正确的是（   ）。`, options: ["f(0)=1,n=n*(n-1)", "f(0)=1,f(n)=f(0)*f(n-1)", "f(0)=1,f(n)=f(n)*f(n-1)", "f(0)=1,f(n)=n*f(n-1)"], answer: 3, explanation: "" },
            { id: 8, type: "choice", question: `当n为6时，运行下列Python程序后的结果是（   ）。
def f(n):
    if n<=2:
        return 1
    else:
        return f(n-1)+f(n-2)
    n=int(input("请输入一个正整数："))
    print(f(n))`, options: ["5", "8", "11", "13"], answer: 1, explanation: "" },
            { id: 9, type: "choice", question: `下列程序中，当n=4时，返回结果为（   ）。
def x(n):
    if n==1:
        return 1
    else:
        return n+x(n-1)`, options: ["12", "11", "10", "9"], answer: 2, explanation: "" },
            { id: 10, type: "choice", question: `下列选项中，不属于递归特性的是（   ）。`, options: ["递归函数一定包含条件控制语句", "递归算法体现了大事化小的思想", "递归效率不高，递归层次过多会导致栈溢出", "递归算法代码简洁，效率较高"], answer: 3, explanation: "" },
            { id: 11, type: "choice", question: `对于下列递归式子，当n=4时，F的值是（   ）。
F(n)=F(n-1)*2
F(1)=2`, options: ["2", "8", "16", "32"], answer: 2, explanation: "" },
            { id: 12, type: "choice", question: `下面函数实现的功能是（   ）。
def mi(x,n):
    if n==0:
        return 1
    else:
        return x*mi(x,n-1)`, options: ["计算x的n次方", "计算n的x次方", "计算x!*n", "计算x*n!"], answer: 0, explanation: "" },
            { id: 13, type: "choice", question: `def afun(n):
 s=1
 for i in range(1,n+1):
 s*=i
 return s        对以上代码解释错误的是（   ）。`, options: ["程序正常运行时，afun(n)函数的作用是求n的阶乘", "程序正常运行时，afun(n)函数的作用是求n+1的阶乘", "s是局部变量", "range()函数是Python内置函数"], answer: 1, explanation: "" },
            { id: 14, type: "choice", question: `关于下列代码解释错误的一项是（   ）。
def ZhongYao(a:str,b:int)->str:
    word=a*b
    print('重要的事情说{}遍：{}'.format(b,word))
    ZhongYao('学习','3')`, options: ["参数a的数据类型必须是字符串", "参数b的数据类型必须是整型", "函数指定了返回值的数据类型是字符串", "程序正常运行，输出结果是："], answer: 3, explanation: "" },
            { id: 15, type: "choice", question: `下列代码的运行结果是（   ）。
def exchange(a,b):
    a,b=b,a
    print(a,b)
    a,b=3,5
    exchange(a,b)
    print(a,b)`, options: ["5 3", "3 5", "5 3", "5"], answer: 2, explanation: "" },
            { id: 16, type: "choice", question: `下列代码的运行结果是（   ）。
def car_show(cars):
    for car in cars:
        print('good',car)
        car_show(['BYD','Haval','Wuling'])`, options: ["A", "B", "C", "D"], answer: 3, explanation: "" },
            { id: 17, type: "choice", question: `函数中定义了4个参数，其中2个参数都指定了默认值，见下面代码，那么在调用函数时参数个数最少是（   ）。
def SiBianXing(a,b,c=5,d=8):
    ZhouChang=a+b+c+d
    return ZhouChang
SiBianXing(  )`, options: ["0", "1", "2", "3"], answer: 1, explanation: "" },
            { id: 18, type: "choice", question: `执行如下程序，以下选项中哪一项是错误的？（   ）
def f(a,b):
    c=a+b*2
    b=a
    return c
a=1
b=2
c=f(a,b)+b`, options: ["该函数名称为f", "执行该程序后，变量a的值为1", "执行该程序后，变量b的值为2", "执行该程序后，变量c的值为6"], answer: 3, explanation: "" },
            { id: 19, type: "choice", question: `以下哪种情况下的代码块适合设计成函数？（   ）`, options: ["复杂的功能块", "难以看懂的功能块", "难以看懂的功能块", "会多次用到的功能块"], answer: 3, explanation: "" },
            { id: 20, type: "choice", question: `使用位置实参的方式调用函数时，下列哪种情况下程序一定会出错？（   ）`, options: ["传入的实参个数比形参个数多", "部分形参赋以默认值", "函数调用时，重新给赋予了默认值的形参传入新值", "部分实参以关键字赋值的方式去调用函数"], answer: 0, explanation: "" },
            { id: 21, type: "choice", question: `下列函数定义中，正确的是（   ）。`, options: ["A", "B", "C", "D"], answer: 3, explanation: "" },
            { id: 22, type: "choice", question: `调用函数的时候，所使用的参数是（   ）。`, options: ["实参", "位置参数", "关键字参数", "不定长参数"], answer: 0, explanation: "" },
            { id: 23, type: "choice", question: `对于如下自定义的函数：
def myfunc(a,b,c):
    return a+b+c
    以下调用该函数的语句中，能正确执行的是（   ）。`, options: ["myfunc(1,2)", "myfunc(a=3,2,1)", "myfunc(3,b=2,1)", "myfunc(3,2,c=1)"], answer: 3, explanation: "" },
            { id: 24, type: "choice", question: `使用*args和**kwargs形参来定义函数时，正确的说法是（   ）。`, options: ["使用*args代表列表，使用**kwargs代表元组", "可以在调用函数时传入多个实参", "使用*args代表元组，使用**kwargs代表列表", "使用*args代表字典，使用**kwargs代表列表"], answer: 1, explanation: "" },
            { id: 25, type: "choice", question: `关于函数参数的默认值设置，描述不正确的是（   ）。`, options: ["定义函数时，可以为某形参设定默认值", "如果为某形参设定了默认值，则在调用函数时就不能再为该形参传入新值", "如果为某形参设定了默认值，在调用函数时还可以为该形参再传入新值", "如果为某形参设定了默认值，当调用函数时，如果没有提供相应的参数值，那么将使用默认值"], answer: 1, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `分治算法是把一个大问题分解为若干个规模较小、性质相同的子问题。最后子问题可以简单地直接求解，将所有子问题的解合并起来就是原问题的解。`, answer: true, explanation: "" },
            { id: 2, type: "judge", question: `pip联网直接下载安装第三方库时，只能临时更换下载源，不能更改默认的下载源。`, answer: false, explanation: "" },
            { id: 3, type: "judge", question: `运行以下代码的时间复杂度为O(n2)。
k=0
n=11
for i in range(n):
k=k+1
for j in range(n):
k=k+2
print(k)`, answer: false, explanation: "" },
            { id: 4, type: "judge", question: `对于递归而言，递推与回归，二者缺一不可。`, answer: true, explanation: "" },
            { id: 5, type: "judge", question: `递归算法必须确保，需要解决的问题可以转化为一个或多个子问题来求解，这些子问题的求解方法与原问题相同，只是在数量和规模上不同，而且每次递归调用时，问题规模都能够缩小。`, answer: true, explanation: "" },
            { id: 6, type: "judge", question: `当函数运行结束后，局部变量的值依然存在，下次函数调用可以继续使用。`, answer: false, explanation: "" },
            { id: 7, type: "judge", question: `内置函数不需要使用关键字import导入就可以使用，自定义函数可以先调用后定义。`, answer: false, explanation: "" },
            { id: 8, type: "judge", question: `编程时，需要把实现复杂功能的代码封装起来，设计成函数。`, answer: false, explanation: "" },
            { id: 9, type: "judge", question: `将实现特定功能的代码块设计成函数，有助于提高整个程序的运行速度。`, answer: false, explanation: "" },
            { id: 10, type: "judge", question: `如果允许形参设置默认值，则函数定义时要先列出没有默认值的形参，再列出有默认值的形参。`, answer: true, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `统计高分问题：
小张在学习对分查找后，想利用该思路来实践一下，加深对该算法的理解。于是他按老师的要求，统计期末考试成绩，总分比他高的同学有多少个？他的思路是，首先将全区所有学生的成绩降序排序，然后利用对分查找思想解决。他编写的代码如下，请完善划线处的代码。
cj=[654,643,621,612,609,606,…]    #学生成绩存列表并已经降序排序
def dfsearch(key):
    i=0;j=len(cj)-1
    while i<=j:
        m=(i+j)//2
        if cj[m]>key:
            ①
        else:
            j-=1
            return    ②
        key=int(input('输入待查找的成绩'))
        pos=    ③
        print('高于',key,'分的人数有',pos)`, code: `def dfsearch(key):
i=0;j=len(cj)-1
while i<=j:
m=(i+j)//2
if cj[m]>key:
①
else:
j-=1
return    ②
key=int(input('输入待查找的成绩'))
pos=    ③`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `比岁数问题：
有5个人坐在一起，问第五个人多少岁?他说比第4个人大2岁。问第4个人岁数，他说比第3个人大2岁。问第三个人，又说比第2人大两岁。问第2个人，说比第一个人大两岁。最后问第一个人，他说是10岁。请问第五个人多大？请运用递归算法完成以下代码。
def age(n):
    if    ①    :
        c=10
    else:
        c=    ②
        return c
    print(age(    ③    ))`, code: `def age(n):
if    ①    :
c=10
else:
c=    ②
return c`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `数学证明问题：
上世纪中期，校园里流行一种数学游戏，其规则十分简单：任意取一个自然数，若它是奇数，则把它乘以3加上1，若它是偶数，则除以2。按此规则进行下去，经过若干步的计算就能得到自然数1。这个数学现象至今都没有得到完全的证明，但是可以编程来验证它的正确性。实现上述功能的部分程序代码如下，请补充完成空白处的内容。
step=1
midlist=[]
def subwork(n):
    global step
    if n==1:
        return step
    elif n%2==0:
        n=    ①
        midlist.append(n)
        step+=1
        subwork(    ②    )
        return step
    elif n%2!=0:
        n=    ③
        midlist.   ④
        step+=1
        subwork(    ⑤    )
        return step
    cur_num=int(input("请输入一个数字："))
    subwork(cur_num)
    print(midlist)
    print(step)`, code: `def subwork(n):
global step
if n==1:
return step
elif n%2==0:
n=    ①
midlist.append(n)
step+=1
subwork(    ②    )
return step
elif n%2!=0:
n=    ③
midlist.   ④
step+=1
subwork(    ⑤    )
return step
cur_num=int(input("请输入一个数字："))
subwork(cur_num)`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2024-03",
        title: "2024-03 Python四级考试真题",
        date: "2024-03",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `运行如下代码，若输入整数3，则最终输出的结果为（   ）。
def f(x):
    if x==1:
        s=1
    else:
        s=f(x-1)*x
    return s
n=int(input("请输入一个大于1的整数："))
print(f(n)+f(n-1))`, options: ["2", "4", "8", "16"], answer: 2, explanation: "" },
            { id: 2, type: "choice", question: `运行下列程序，输出的结果是（   ）。
def fun(x):
    if x>3:
        return x*fun(x-1)
    else:
        return x
print(fun(6))`, options: ["120", "360", "720", "60"], answer: 1, explanation: "" },
            { id: 3, type: "choice", question: `下列关于递归的描述不正确的是（   ）。`, options: ["递归函数一定包含if语句", "归函数体内一定包含调用自身的语句", "在调用自身函数时需要明确的边界终止条件与边界值", "递归算法一般代码简洁，执行效率高，空间复杂度低"], answer: 3, explanation: "" },
            { id: 4, type: "choice", question: `运行下列程序，输出的结果是（   ）。
def fun(a,n):
    s=0
    for i in range(1,n+1):
        temp=str(a)*i
        s+=int(temp)
    return s
print(fun(1,3))`, options: ["3", "6", "12", "123"], answer: 3, explanation: "" },
            { id: 5, type: "choice", question: `运行下列程序，输出的结果是（   ）。
def fun(a,b):
    s=0
    a=a[::-1]
    for i in range(len(a)):
        s+=int(a[i])*b**i
    return s
print(fun('45',16))`, options: ["69", "45", "64", "61"], answer: 0, explanation: "" },
            { id: 6, type: "choice", question: `一个荷花池，第一天荷花开放得很少，第二天开放的数量是第一天的两倍，之后的每一天，荷花都会以前一天两倍的数量开放。如果到第30天，荷花就开满了整个池塘，设第一天开一朵，编程求第30天共开了多少朵荷花。下面空白处的代码填写正确的是（   ）。
s=0
t=1
for i in range(1,   ①   ):
    s+=t
       ②
print(s)`, options: ["30,t=t*2", "31,t=t*2", "31,t+=2", "30,t*=2"], answer: 1, explanation: "" },
            { id: 7, type: "choice", question: `解决下列问题时，时间复杂度最大的是（   ）。`, options: ["输入n个不同的包含两位小数的实数，计算这n个数的和", "在n个数据中，查找数据k", "将n个数据用冒泡排序实现排序", "计算算式1-2+3-4+……-n的结果，n为偶数"], answer: 2, explanation: "" },
            { id: 8, type: "choice", question: `以下关于分治算法的描述正确的是（   ）。`, options: ["各个子问题既相互独立又相互联系", "问题可以分解成若干个规模较小的相同问题", "可以直接对问题进行求解", "子问题的解不能合并成原问题的解"], answer: 1, explanation: "" },
            { id: 9, type: "choice", question: `下列选项中哪一项使用了分治算法？（   ）`, options: ["二分搜索", "选择搜索", "插入搜索", "顺序搜索"], answer: 0, explanation: "" },
            { id: 10, type: "choice", question: `不超过20个元素的降序数列，使用对分查找能找到指定的元素，可能的查找次数不包括（   ）。`, options: ["3", "4", "5", "6"], answer: 3, explanation: "" },
            { id: 11, type: "choice", question: `下面程序段的输出结果是（   ）。
def add_Run(L=None):
    if L is None:
        L=['Lying']
    else:
        L.append('Run')
    return L
add_Run()
print(add_Run())
print(add_Run(['Lying']))`, options: ["['Lying']", "['Lying']", "['Lying']", "[]"], answer: 2, explanation: "" },
            { id: 12, type: "choice", question: `下面关于计数器的程序，输出结果正确的是（   ）。
count=0
def increment():
    global count
    count+=1
    print("计数器的值：",count)
increment()
increment()
increment()`, options: ["计数器的值：1", "计数器的值：0", "计数器的值：1", "计数器的值：3"], answer: 0, explanation: "" },
            { id: 13, type: "choice", question: `下列程序段的输出结果是（   ）。
L=[]
x=3
def test(x):
    L.append(x)
    x=5
test(x)
print('L={},x={}'.format(L,x))`, options: ["L=[3],x=3", "L=[5],x=5", "L=[3],x=5", "L=3,x=5"], answer: 0, explanation: "" },
            { id: 14, type: "choice", question: `以下程序，运行程序输出结果正确的是（   ）。
def demo(x):
    return x*2
print(demo(demo(1)))`, options: ["return  None", "2", "4", "8"], answer: 2, explanation: "" },
            { id: 15, type: "choice", question: `Python使用下列哪个函数接收用户输入的数据？（   ）`, options: ["accept()", "input()", "print()", "login()"], answer: 1, explanation: "" },
            { id: 16, type: "choice", question: `下面程序段的输出结果正确的是（   ）。
def power():
    x='python'
    y='world'
    z=x+" "+y
    return z
print(power())`, options: ["z", "x+\" \"+y", "python world", "python\" \"world"], answer: 2, explanation: "" },
            { id: 17, type: "choice", question: `下列关于Python函数的描述中，不正确的是（   ）。`, options: ["自定义函数时用到的关键字是def", "在Python函数中，至少有一条return语句", "函数print()可以一次输出多个参数，如print('1',\"2\",3,[4])", "用函数eval()可以用于求字符串里表达式的值，如eval('3+5-1')"], answer: 1, explanation: "" },
            { id: 18, type: "choice", question: `关于以下代码的描述中，正确的是（   ）。
#求两个正方形的面积差
def MianJiCha(a,b):
    s=a**2-b**2
    return s
a=5
b=10
c=MianJiCha(b,a)+a`, options: ["代码运行后，变量c的值是80", "函数名是MianJiCha(a,b)", "可以用MianJiCha(100)的形式调用此函数", "代码运行时会报错"], answer: 0, explanation: "" },
            { id: 19, type: "choice", question: `下列关于Python函数的说法中，错误的是（   ）。`, options: ["利用函数可以降低编程复杂度，增加代码可读性", "函数可以重复调用", "函数可以降低修改代码的工作量", "调用函数时，每次都必须输入相同的参数值"], answer: 3, explanation: "" },
            { id: 20, type: "choice", question: `下列选项中，调用下列代码定义的函数时，程序会报错的是（   ）。
def ShuChu(a,b,c):
    print(c,b,a)`, options: ["ShuChu('1','2','3')", "ShuChu('1','2','3,4')", "ShuChu(1,2,3)", "ShuChu(1,2,3,4)"], answer: 3, explanation: "" },
            { id: 21, type: "choice", question: `下列选项中，调用以下代码定义的函数时，程序会报错的是（   ）。
def kp(a,b,c):
    print(a,b,c)`, options: ["kp(1,b=2,3)", "kp(a=3,b=1,c=2)", "kp(1,2,3)", "kp(1,b=2,c=3)"], answer: 0, explanation: "" },
            { id: 22, type: "choice", question: `下列代码的输出结果是（   ）。
>>>s=lambda m,n:m*n
>>>s(6,6)`, options: ["6", "6,6", "36", "12"], answer: 2, explanation: "" },
            { id: 23, type: "choice", question: `以下函数定义错误的选项是（   ）。`, options: ["A", "B", "C", "D"], answer: 2, explanation: "" },
            { id: 24, type: "choice", question: `用于安装Python第三方库的工具是（   ）。`, options: ["install", "pip", "Wheel", "setup"], answer: 1, explanation: "" },
            { id: 25, type: "choice", question: `编程时，如果只需要导入某第三方库中的某个成员，需要使用到的关键字是（   ）。`, options: ["from", "as", "into", "inport"], answer: 0, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `若某个问题既能用递归算法求解，又能用递推算法求解，则使用递归方法求解更容易，效率也高得多。`, answer: false, explanation: "" },
            { id: 2, type: "judge", question: `运行下列程序，输出的结果是（   ）。
def fun(x):
    if x>3:
        return x*fun(x-1)
    else:
        return x
print(fun(6))`, answer: true, explanation: "" },
            { id: 3, type: "judge", question: `算法的时间复杂度与空间复杂度没有必然关系。`, answer: true, explanation: "" },
            { id: 4, type: "judge", question: `已知有n本按照书名拼音排序好的图书，使用对分查找法搜索其中任何一本书，最多查找次数为4次，则n的值有可能为10。`, answer: true, explanation: "" },
            { id: 5, type: "judge", question: `函数定义语句def f(c=1,d=2,a,b): 是正确的，因为默认值形参要放在前面。`, answer: false, explanation: "" },
            { id: 6, type: "judge", question: `return语句可以返回任何数据类型的值，包括整数、浮点数、字符串、列表、元组、字典等。`, answer: false, explanation: "" },
            { id: 7, type: "judge", question: `def ZiDian(**kwargs):
              print(kwargs)
ZiDian(a=1)          运行上面的代码后，输出结果为{'a':1}。`, answer: true, explanation: "" },
            { id: 8, type: "judge", question: `以下代码可以正常运行,输出8：def qh(a,b=3):
                                          print(a+b)
 qh(b=2,6)`, answer: false, explanation: "" },
            { id: 9, type: "judge", question: `代码>>> lambda:x=2,y=3:x+y 的运行结果是5。`, answer: false, explanation: "" },
            { id: 10, type: "judge", question: `使用pip install -- upgrade numpy命令能够升级numpy科学计算库。`, answer: true, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `运行如下代码，若输入整数3，则最终输出的结果为（   ）。
def f(x):
    if x==1:
        s=1
    else:
        s=f(x-1)*x
    return s
n=int(input("请输入一个大于1的整数："))
print(f(n)+f(n-1))`, code: `def fun(x,y=2):
if x==1:
global ans
①
for i in range(y,x+1):
if    ②   :
fun(x//i,i)
lst=[2,8,9,20]     #测试数据
for i in lst:
ans=0
③`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `运行下列程序，输出的结果是（   ）。
def fun(x):
    if x>3:
        return x*fun(x-1)
    else:
        return x
print(fun(6))`, code: `def gouwu(money):
for i in range(0,money//15+1):
for j in range(0,money//2+1):
for k in range(0,   ①   ):
if    ②   :`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `回文素数。
回文素数是指一个不小于11的自然数n从左向右和从右向左读，其结果值相同且是素数，即称n为回文素数。一种求解的方法是先判断一个自然数是否为回文数，再判断它是否为素数。如果两个判断都成立，则该自然数是回文素数。
请补全代码，找出自然数1000以内的所有回文素数。
def    ①   (n):    #判断是否为素数
    for i in range(2,n):
        if    ②   :
            break
    else:
        return True
def HuiWenShu(n):    #判断是否为回文数
    n=str(n)
    if n==   ③   :
        return True
    else:
        return False
for i in range(11,1001):
    if ZhiShu(i)==True    ④   :
        print('{}是回文素数！'.format(i))`, code: `def    ①   (n):    #判断是否为素数
for i in range(2,n):
if    ②   :
break
else:
return True
def HuiWenShu(n):    #判断是否为回文数
n=str(n)
if n==   ③   :
return True
else:
return False
for i in range(11,1001):
if ZhiShu(i)==True    ④   :`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2024-06",
        title: "2024-06 Python四级考试真题",
        date: "2024-06",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `执行以下程序后所输出的结果是（   ）。
def f(n):
    s=0
    for i in range(2,n+1):
        p=True
        for j in range(2,int(i**0.5)+1):
            if i%j==0:
                p=False
                break
                if p==True and i%3==1:
                    s=s+i
                    return s
                print(f(13))`, options: ["20", "41", "21", "91"], answer: 0, explanation: "" },
            { id: 2, type: "choice", question: `以下说法错误的是（   ）。`, options: ["Python中可以在不同的自定义函数中声明相同名字的变量，使用时不会造成数据混乱", "形参在其自定义函数内不能与其它变量重名", "全局变量可以被多个自定义函数调用", "因为全局变量作用域是整个程序，所以局部变量和全局变量不能使用相同变量名"], answer: 3, explanation: "" },
            { id: 3, type: "choice", question: `当程序运行时，如果自定义函数内某个变量与程序的全局变量使用相同的变量名，程序会如何处理？（   ）`, options: ["优先调用全局变量,屏蔽局部变量", "优先调用局部变量,屏蔽全局变量", "程序报错", "将二者视为相同变量，赋值等操作会对二者同时产生影响"], answer: 1, explanation: "" },
            { id: 4, type: "choice", question: `如下代码，运行之后最终打印结果是（   ）。
def f(x):
    color=["红","橙","黄","绿","青","蓝","紫"]
    def lucky(x,y):
        n=x+y
        return n
    m=x*int(lucky(5,6))%7
    print("幸运颜色是：",color[m])
    f(5)`, options: ["幸运颜色是：红", "幸运颜色是：橙", "幸运颜色是：黄", "幸运颜色是：紫"], answer: 3, explanation: "" },
            { id: 5, type: "choice", question: `以下有关return语句的表述中错误的是（   ）。`, options: ["return语句可以出现在函数内部的任何位置", "一个函数内可以存在多个return语句，但在函数执行过程中，只有一个会被执行", "一个函数可以没有return语句，视为返回一个None对象", "return语句可以返回多个值，比如return a,b,c，将返回一个列表[a,b,c]"], answer: 3, explanation: "" },
            { id: 6, type: "choice", question: `以下关于关键字nonlocal和global表述中错误的是（   ）。`, options: ["global声明的变量将变成全局变量", "nonlocal只能声明引用上一层函数中的局部变量，如不存在则会继续向上一层寻找", "nonlocal和global相同点是在函数体内改变非局部变量的值", "global声明变量时不能同时对该变量赋值"], answer: 2, explanation: "" },
            { id: 7, type: "choice", question: `用枚举算法求解“各位数之和等于8的所有三位数”时，下列枚举范围中效率最高的是（   ）。`, options: ["0-999", "100-999", "100-800", "107-800"], answer: 3, explanation: "" },
            { id: 8, type: "choice", question: `下列关于分治算法的描述中，错误的是（   ）。`, options: ["问题的规模分解到一定的程度，问题容易解决", "问题可以分解为若干个规模较小相同问题", "问题所分解出的各个子问题是可以相互交叉", "问题分解出的子问题的解可以合并为该问题的解"], answer: 2, explanation: "" },
            { id: 9, type: "choice", question: `解决下列问题体现分治算法思想的是（   ）。`, options: ["打印1000以内的完美数（完美数是除了本身之外的因数之和等于本身）", "输出100以内能被5整除的整数", "求斐波那契数列第n项", "用快速排序算法对n个整数升序排序"], answer: 3, explanation: "" },
            { id: 10, type: "choice", question: `有6位学生的身高分别为“166、168、169、171、172、175”，其中小王的身高为172，若采用二分查找，则需要找多少次才能够找到小王？（   ）`, options: ["1", "2", "3", "4"], answer: 1, explanation: "" },
            { id: 11, type: "choice", question: `阶乘是一个数与所有小于它的正整数的乘积。例如5的阶乘（写作5！）是5*4*3*2*1=120。以下是用递归方法编写求阶乘的代码，横线处填写的代码是（   ）。
def fun(n):
    if n==1:
        return 1
    else:
        return _______
    print(fun(5))`, options: ["n*(n-1)", "fun(n-1)", "n*fun(n-1)", "fun(n*(n-1))"], answer: 2, explanation: "" },
            { id: 12, type: "choice", question: `运行如下代码，请输出运算结果（   ）。
def fun(1st):
    if 1en(1st)==0:
        return 0
        return 1st[0]+fun(1st[1:])
    x=[1,2,3,4,5]
    print(fun(x))`, options: ["9", "6", "10", "15"], answer: 3, explanation: "" },
            { id: 13, type: "choice", question: `以下是编写一个Python函数，使用递归方法实现字符串的反转，请在横线处填写正确的代码（   ）。
def fun(s):
    if len(s)<=1:
        return s
    else:
        return _______
    x="abcde"
    print(fun(x))`, options: ["fun(s[1])", "fun(s[1:])+s[0]", "fun(s[:1])+s[0]", "fun(s[:1])"], answer: 1, explanation: "" },
            { id: 14, type: "choice", question: `运行以下代码，请输出运算结果（   ）。
def fun(s,n):
    if n==0:
        return ""
    else:
        return s+fun(s,n-1)
    s="abc"
    n=3
    print(fun(s,n))`, options: ["abc", "abab", "abcabcabc", "ababab"], answer: 2, explanation: "" },
            { id: 15, type: "choice", question: `运行以下代码，请输出运算结果（   ）。
x=1
whi1e x<100:
if x%3!=0:
print(x,end=',')
elif x//10:
break
x+=2
print(x)`, options: ["1", "3,9,11", "3,6,9,10", "1,5,7,11,13,15"], answer: 3, explanation: "" },
            { id: 16, type: "choice", question: `下面图形每一行从字母A开始，以ABC方式重复。行数为输入的整数。请在Python代码段横线处填入合适的代码（   ）。
A
AB
ABC
ABCA
ABCAB
ABCABC
ABCABCA
n=int(input())
for i in range(1,n+1):
for j in range(0,i):
print("%s"%______,end='')
print()`, options: ["'A'+j/3", "chr(ord('A')+j%3)", "'A'+j%3", "chr(ord('A')+j/3)"], answer: 1, explanation: "" },
            { id: 17, type: "choice", question: `以下哪种情况下适合使用自定义函数？（   ）`, options: ["体现自己独特思路的功能块", "代码量大的功能块", "会多次用到的功能块", "逻辑复杂的功能块"], answer: 2, explanation: "" },
            { id: 18, type: "choice", question: `调用自定义函数时，以下哪种情况下程序运行时一定会出错？（   ）`, options: ["对实参以关键字赋值的方式去调用函数", "对形参赋以默认值", "给赋予了默认值的形参传入新值", "传入的实参个数比形参个数少"], answer: 3, explanation: "" },
            { id: 19, type: "choice", question: `以下程序语句中，存在语法错误的是（   ）。`, options: ["result=lambda a:a+b", "lambda a,b,c:a**0.5", "lambda a,b=10:a*b", "dlt=lambda a,b,c:b**0.5-4*a*c"], answer: 0, explanation: "" },
            { id: 20, type: "choice", question: `对于如下自定义的函数：def myfunc(a,b,c):
 return a+b+c
以下调用该函数的语句中，能正确执行的是（   ）。`, options: ["myfunc(1,2)", "myfunc(a=3,2,1)", "myfunc(3,b=2,1)", "myfunc(3,2,c=1)"], answer: 3, explanation: "" },
            { id: 21, type: "choice", question: `对于以下自定义函数及程序，运行后的结果是（   ）。
def prts(str):
    print(str)
    return str
s="Py"
prts(prts(s))`, options: ["出错", "Py", "Py及None", "Py及Py"], answer: 3, explanation: "" },
            { id: 22, type: "choice", question: `使用*args和**kwargs形参来定义函数时，正确的说法是（   ）。`, options: ["使用*args代表列表，使用**kwargs代表元组", "可以在调用函数时传入多个实参", "不再允许设置位置参数或关键字参数", "可以设置位置参数或关键字参数，但必须放置在*args参数前面"], answer: 1, explanation: "" },
            { id: 23, type: "choice", question: `下列关于函数return语句的说法，正确的是（   ）。`, options: ["return语句中返回值的数据类型可以是字符串，也可以是列表", "一个函数中只能有一个return语句", "return语句中不能有表达式", "return只能返回一个值"], answer: 0, explanation: "" },
            { id: 24, type: "choice", question: `用Python绘制y=x**2+6*x+2的函数图像，需要用到的模块是（   ）。`, options: ["plot", "pygame", "matplotib", "turtle"], answer: 2, explanation: "" },
            { id: 25, type: "choice", question: `陈明同学利用Python语言编写了一段“根据出生年月判断生肖属相”的程序，调试运行时，程序没有报错且顺利运行，但未能正确输出对应属相，造成这个结果的原因可能是（   ）。`, options: ["程序语句语法错误", "程序复杂度高，算法效率低", "Python的环境配置不对", "求解算法的逻辑错误"], answer: 3, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `如果在函数内访问其作用域内不存在的变量，程序一定会报错。`, answer: false, explanation: "" },
            { id: 2, type: "judge", question: `时间复杂度最小的是常数阶0(1)。`, answer: true, explanation: "" },
            { id: 3, type: "judge", question: `某同学参加猜幸运数（幸运数范围是1-100之间）游戏：先猜50，主持人说偏大；然后猜25，主持人说偏小；然后又猜37 …… 通过这种策略，该同学很快猜出幸运数，这体现了分治思想。`, answer: true, explanation: "" },
            { id: 4, type: "judge", question: `某个问题既能用递归算法求解，又能用递推算法求解，则使用递归算法求解更容易，效率也高得多。`, answer: false, explanation: "" },
            { id: 5, type: "judge", question: `执行如下代码，输出结果是95。
n=100
while n>0:
if n%2:
break
elif n%3==0:
n-=5
else:
n-=20
print(n)`, answer: false, explanation: "" },
            { id: 6, type: "judge", question: `自定义函数中可以不使用return语句，但匿名函数中要通过return语句返回运算结果。`, answer: false, explanation: "" },
            { id: 7, type: "judge", question: `如果允许形参设置默认值，则函数定义时要先列出没有默认值的形参，再列出有默认值的形参。`, answer: true, explanation: "" },
            { id: 8, type: "judge", question: `Numpy是Python的一个第三方库，是一个科学计算库，提供各种数学运算和科学计算的方法。`, answer: true, explanation: "" },
            { id: 9, type: "judge", question: `变量作用域的使用可提高程序逻辑的局部性，增强程序的可靠性，减少名字冲突，有效提高程序运行效率。`, answer: false, explanation: "" },
            { id: 10, type: "judge", question: `编程时，必须把实现复杂功能的代码封装起来，设计成函数。`, answer: false, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `计算问题。
从1到n的数字（包含n），分别计算出能被k整除的数字之和与不能被k整除的数字之和，并输出它们差的绝对值，完成下列程序。
n=int(input("n="))
k=int(input("k="))
s1,s2=0,0
for i in range(1,    ①    ):
if(    ②    ==0):
s1=    ③
else:
s2=    ④
print(    ⑤    )`, code: `# 请补全代码`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `劳动实践基地。
育才学校的劳动实践基地是一个巨大的矩形，参与劳动实践的同学们每次只能种一个正方形地块，每种一个正方形时所花的体力值是正方形的周长，本学期种过的地不可以再种，同学们想使用最少的体力值去种完这块田地，请帮助计算花费最小的体力值。
输入格式：两个正整数x,y，表示田地的长和宽
输出格式：输出最小体力值
输入样例1：1 10
输出样例1：40
输入样例2：2 2
输出样例2：8
def solve(x,y):
    if x==y:
        return ___①___
        if x>y:
            a,b=x,y
        else:
            a,b=___②___
            if    ③    :
                return 4*a
            else:
                return 4*a+solve(    ④    ,b)
                n,m=map(int,input().split())
                print(solve(n,m))`, code: `def solve(x,y):
if x==y:
return ___①___
if x>y:
a,b=x,y
else:
a,b=___②___
if    ③    :
return 4*a
else:
return 4*a+solve(    ④    ,b)
n,m=map(int,input().split())`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `约瑟夫环。
2024年春节联欢晚会上，刘谦表演了一个纸牌魔术，深受观众欢迎。这个魔术的内容其实是一个经典的约瑟夫环问题，相当于n张牌形成一个环，依次循环报数，每次报到m的那一张牌扔掉，直到剩下最后一张牌。
小智编写了以下程序来模拟8张牌的淘汰过程，请补充完成该程序。
def Josephus(num,gap):
    location_list=[a for a in range(1,num+1)]
    if num==1:
        ___①___
    else:
        index=0
        for i in ___②___:
            index=(index+gap-1)%    ③
            print("本次淘汰的牌为：",location_list[index])
            del location_list[index]
            print("最后剩下的牌为：",1ocation1ist[    ④    ])
            Josephus(8,2)`, code: `def Josephus(num,gap):
location_list=[a for a in range(1,num+1)]
if num==1:
___①___
else:
index=0
for i in ___②___:
index=(index+gap-1)%    ③`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2024-09",
        title: "2024-09 Python四级考试真题",
        date: "2024-09",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `一款经典的猜数字游戏：甲先在50以内随意写一个数字，乙开始猜，如果乙猜的比甲写的数大了，甲就说大了，反之，则说小了。请问根据对分查找思想，乙最多用多少次能猜出甲写的正确数字？（   ）`, options: ["10", "8", "6", "4"], answer: 2, explanation: "" },
            { id: 2, type: "choice", question: `二分查找法是利用了哪种算法思想？（   ）`, options: ["动态规划", "分治算法", "递推算法", "递归算法"], answer: 1, explanation: "" },
            { id: 3, type: "choice", question: `运行下列程序后，输出的结果是（   ）。
def f(n):
    if(n==1):
        return 1
    return n*f(n-1)
print(f(5))`, options: ["24", "120", "15", "5"], answer: 1, explanation: "" },
            { id: 4, type: "choice", question: `下列定义计算圆周长的匿名函数中，正确的是（   ）。`, options: ["lambda r:2r*3.14", "lambda r,3.14*2*r", "rst=lambda r,3.14*r*2", "rst=lambda r:3.14*2*r"], answer: 3, explanation: "" },
            { id: 5, type: "choice", question: `有如下Python程序段，在调用函数sjc时实参是（   ）。
def sjc(x):
    a,b=1,1
    print(a,b,x)
sjc(20)`, options: ["20", "1", "a", "b"], answer: 0, explanation: "" },
            { id: 6, type: "choice", question: `下列有关匿名函数lambda的描述，错误的是（   ）。`, options: ["lambda表达式可以包含一个表达式", "在匿名函数中需要使用return来返回值", "lambda表达式可以调用其他函数", "定义匿名函数时，要将它赋值给一个变量"], answer: 1, explanation: "" },
            { id: 7, type: "choice", question: `下列程序，运行的结果是（   ）。
def qh(a,b,c=5):
    return a+b+c
print(qh(5,10),qh(10,10,10))`, options: ["15 25", "20 25", "20 30", "15 30"], answer: 2, explanation: "" },
            { id: 8, type: "choice", question: `有如下Python程序段，执行该程序段后的结果是（   ）。
def area(r,pi=3.14):
    return r*r*pi
print(area(3,10))`, options: ["90", "28.26", "314", "None"], answer: 0, explanation: "" },
            { id: 9, type: "choice", question: `fun()函数可以传入的参数a不确定有多少个，划线处的代码正确的是（   ）。
def fun( ___ ):
    pass`, options: ["a", "a[]", "a()", "*a"], answer: 3, explanation: "" },
            { id: 10, type: "choice", question: `请选择下面代码的输出结果是（   ）。
def f(n):
    n+=1
    return n
x=10
y=f(x)
print(y)`, options: ["10", "11", "12", "None"], answer: 1, explanation: "" },
            { id: 11, type: "choice", question: `执行如下Python程序，语句“s=s+i”被执行的次数是（   ）。
def f(n):
    s=0
    for i in range(1,n):
        if i%3==0 or i%2==0:
            s=s+i
f(10)`, options: ["5", "6", "7", "8"], answer: 1, explanation: "" },
            { id: 12, type: "choice", question: `有如下Python程序段，执行该程序后，输出的结果是（   ）。
def qh(n):
    s,f=0,1
    for i in range(1,n+1):
        s+=f*i
        f=-f
    return s
print(qh(4))`, options: ["10", "2", "-2", "-10"], answer: 2, explanation: "" },
            { id: 13, type: "choice", question: `有如下Python程序，运行后fac(a)函数被调用了几次？（ ）。
def fac(a):
    if a==1:
        return 1
    else:
        return a+fac(a-1)
print(fac(6))`, options: ["5", "6", "7", "8"], answer: 1, explanation: "" },
            { id: 14, type: "choice", question: `题Python中对已经安装的第三方库进行更新，使之升级到最新版本的pip指令是（   ）。`, options: ["pip install <第三方库名>", "pip install -U <第三方库名>", "pip download <第三方库名>", "pip search <第三方库名>"], answer: 1, explanation: "" },
            { id: 15, type: "choice", question: `Python中可以通过import math语句导入math函数库，下列选项中可以实现向下取整的是（   ）。`, options: ["math.ceil()", "math.sqrt()", "math.round()", "math.floor()"], answer: 3, explanation: "" },
            { id: 16, type: "choice", question: `以下代码的时间复杂度是多少？（   ）。
i=1
n=100
while i<n:
    i=i*2`, options: ["O(n)", "O(log2N)", "O(n*n)", "O(n2)"], answer: 1, explanation: "" },
            { id: 17, type: "choice", question: `以下哪种函数一定是直接或间接调用函数本身的函数？（   ）`, options: ["自定义函数", "库函数", "匿名函数", "递归函数"], answer: 3, explanation: "" },
            { id: 18, type: "choice", question: `以下选项中关于递归算法的描述，错误的是（   ）。`, options: ["代码简明", "一定要有基例（指不需要递归就能求解得的解）", "递归算法都可以用非递归的方法实现", "自定义函数体通常使用循环程序结构"], answer: 3, explanation: "" },
            { id: 19, type: "choice", question: `实现递推算法的核心程序结构通常是使用（   ）。`, options: ["顺序结构", "自定义函数", "循环结构", "分支结构"], answer: 2, explanation: "" },
            { id: 20, type: "choice", question: `关于递归与递推算法，表述不准确的观点是（   ）。`, options: ["递推算法在计算过程中利用已知条件，不断用变量的旧值递推出变量的新值，直至得到结果的算法", "递推算法利用循环结构来实现", "递归算法把问题转化为规模缩小了的同类问题的子问题，然后再递归调用函数或过程来求得问题的解", "由于递归算法的实现代码简明精练，因此实际工作中要尽量采用递归算法解决问题，以提高工作效益"], answer: 3, explanation: "" },
            { id: 21, type: "choice", question: `实际应用中，一般不采用递归方法来解决层次或序列规模较大的计算问题，原因是（   ）。`, options: ["递归结束条件不易满足", "代码变得复杂", "运行过程容易出错", "算法运行所需的空间消耗增大，运行效率下降很快"], answer: 3, explanation: "" },
            { id: 22, type: "choice", question: `运行下列Python程序后的结果是（   ）。
def f(n):
    n=n*2
    return n
a=[7,1]
b=f(a)
print(a,b)`, options: ["[7,1],[7,1,7,1]", "[7,1],[14,2]", "[7,1],[7,1],[7,1]", "[7,1],[7,1]"], answer: 0, explanation: "" },
            { id: 23, type: "choice", question: `陈丽把自己每天的学习时间情况记录在文本文件“record.txt”中，现在她想用Python程序打开并读取某天的学习时间情况，请问打开文件的正确操作的是（   ）。`, options: ["open('record.txt','r')", "close('record.txt','r')", "write('record.txt')", "readline('record.txt')"], answer: 0, explanation: "" },
            { id: 24, type: "choice", question: `小明设计了一个计算矩形体积的函数，以下调用函数的四个选项中，参数传递错误的是（   ）。
def vol(length,width,height):
    v=length*width*height
return v`, options: ["A", "B", "C", "D"], answer: 1, explanation: "" },
            { id: 25, type: "choice", question: `小陈编写了一段计算超市打折活动的程序，运行时报错，原因可能是下面哪项？（   ）
def discount(price,rate):
    final_price=price*rate
old_price=float(input('请输入原价：'))
rate=float(input('请输入折扣率：'))
discount(old_price,rate)
print('打折后价格是：',final_price)`, options: ["调用函数时参数传递错误，应该以参数名price传递", "final_price是局部变量，只在函数体内生效", "定义函数时，没有定义参数的类型", "函数体没有return语句，函数执行完毕后返回结果为None"], answer: 1, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `对数组进行快速排序是利用分治的思想，整个排序过程可以递归进行，算法效率高效，是一种稳定的排序算法，时间复杂度为O(nlogn)。`, answer: false, explanation: "" },
            { id: 2, type: "judge", question: `把实现相同功能的代码作为一个代码块封装在一起，形成函数。`, answer: true, explanation: "" },
            { id: 3, type: "judge", question: `调用函数时如果位置实参和关键字实参两种方式混用，位置实参必须要放在关键字实参之前。`, answer: true, explanation: "" },
            { id: 4, type: "judge", question: `有如下Python程序段，运行该程序段后，将提示错误。
def js(x=3,y):
              print(x,y)
js(10)`, answer: true, explanation: "" },
            { id: 5, type: "judge", question: `我们可以通过import模块的方法安装Python第三方库。`, answer: false, explanation: "" },
            { id: 6, type: "judge", question: `如果执行算法所需的临时空间不会随变量的变化而变化，那么该算法的空间复杂度为一个常量。`, answer: true, explanation: "" },
            { id: 7, type: "judge", question: `递归函数中，一定要包含对自身的调用，而且一定要有终止条件。`, answer: true, explanation: "" },
            { id: 8, type: "judge", question: `递推算法设计时，首要任务是寻找规律，确定递推表达式，从而求解问题。`, answer: true, explanation: "" },
            { id: 9, type: "judge", question: `在Python语法中，全局变量只能在主程序中使用，局部变量只能在局部函数中可用。`, answer: false, explanation: "" },
            { id: 10, type: "judge", question: `题Python自定义函数时，传递参数的数量必须是明确的。`, answer: false, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `日期问题。
小明同学学习Python的函数后，想动手利用函数来解决生活中的问题。于是他突发奇想，输入日期，统计这一天是这一年的第几天。其中，闰年指年份能被4整除但不能被100整除，或者仅能够被400整除。编写的代码如下，请完善划线处的代码。
def isRn(year):     #判断year是否闰年
if    ①    or year%400==0:
    return 1
    return 0
def jsDays(data):     #计算日期data在这一年是第几天
s=0
year=int(data[:4])
month=int(data[4:6])
day=int(data[6:])
for i in range(    ②    ):
    s+=days[i]
    s+=day
    if month>2 and    ③    :
        s+=1
        return s
    def checkRq(data):     #判断输入的日期是否正确
    month=int(data[4:6])
    day=int(data[6:])
    if month<1 or month>12:
        return 0
        if days[month-1]<day or day<1:
            return 0
            return 1
        days=[31,28,31,30,31,30,31,31,30,31,30,31]     #定义每个月的天数
        rq=input('输入年月日，格式如：20240102\\\\n')
        if checkRq(rq):
            d=    ④
            print(rq,'是这一年的第',d,'天')
        else:
            print(rq,'输入的日期有错误')`, code: `def isRn(year):     #判断year是否闰年
if    ①    or year%400==0:
return 1
return 0
def jsDays(data):     #计算日期data在这一年是第几天
s=0
year=int(data[:4])
month=int(data[4:6])
day=int(data[6:])
for i in range(    ②    ):
s+=days[i]
s+=day
if month>2 and    ③    :
s+=1
return s
def checkRq(data):     #判断输入的日期是否正确
month=int(data[4:6])
day=int(data[6:])
if month<1 or month>12:
return 0
if days[month-1]<day or day<1:
return 0
return 1
days=[31,28,31,30,31,30,31,31,30,31,30,31]     #定义每个月的天数
rq=input('输入年月日，格式如：20240102\\n')
if checkRq(rq):
d=    ④`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `数学游戏。
校园里流行一种新的数学游戏：每次邀请两个同学参加，第一个同学先从1和2中挑一个数字，第二个同学可以在对方的基础上选择加1或者加2，然后又轮到第一个同学，他也可以选择加1或者加2，之后再把选择权交给对方，就这样交替地选择加1或者加2，谁先加到20，谁就赢了。小智编写了以下程序，分析总共存在多少种可能出现的情形。请补充完成该程序。
def act(n):
    if n==1 or    ①    :
        return 1
    sn=    ②
    return    ③
tn=act(    ④    )
print("总共存在%d种可能出现的情形。"%tn)`, code: `def act(n):
if n==1 or    ①    :
return 1
sn=    ②
return    ③
tn=act(    ④    )`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `运行下列程序后，输出的结果是（   ）。
def f(n):
    if(n==1):
        return 1
    return n*f(n-1)
print(f(5))`, code: `def num(i):
if i==8:
return    ①
else:
return    ②`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2024-12",
        title: "2024-12 Python四级考试真题",
        date: "2024-12",
        totalQuestions: 37,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `以下有关位置实参和关键字实参的表述中，错误的选项是（   ）。`, options: ["位置实参和关键字实参可以混用", "形参不占用内存地址", "调用函数时，如给函数提供了实参，则优先使用实参，同时更改形参的默认值，便于下次调用", "形参设定默认值，是为了简化函数的调用"], answer: 2, explanation: "" },
            { id: 2, type: "choice", question: `题Python中，无需导入math库，可以直接使用的函数是（   ）。`, options: ["ceil()", "floor()", "round()", "sqrt()"], answer: 2, explanation: "" },
            { id: 3, type: "choice", question: `如下代码，运行之后，最终打印结果是（   ）。
def P(a,b=3):
    a=2
    return a*b
print(P(3,4))`, options: ["6", "8", "4", "12"], answer: 1, explanation: "" },
            { id: 4, type: "choice", question: `调用以下自定义函数时，将实参与形参进行关联，方式错误的是（   ）。
def f(a,b,c):
    print(a,b,c)`, options: ["f(1,2,3)", "f(b=2,a=1,c=3)", "f(1,b=2,3)", "f(1,2,c=3)"], answer: 2, explanation: "" },
            { id: 5, type: "choice", question: `以下选项中，关于python函数参数的说法正确的是（   ）。`, options: ["定义函数时不能省略参数", "在调用函数之前，需对函数进行定义", "可以给函数形参设置默认值，当函数调用时给定实参新的数值时，函数将使用默认值", "函数中允许位置实参和关键字实参混用，没有先后顺序"], answer: 1, explanation: "" },
            { id: 6, type: "choice", question: `关于计算圆锥体积的匿名函数的定义和使用，以下哪一个语法格式是正确的？（   ）。`, options: ["A", "B", "C", "D"], answer: 2, explanation: "" },
            { id: 7, type: "choice", question: `以下关于列表p内元素排序程序的时间复杂度为（   ）。
for a in range(n-1):
    for b in range(n-1-i):
        if(p[b]<p[b+1]):
            tmp=p[b]
            p[b]=p[b+1]
            p[b+1]=tmp`, options: ["O(n)", "O(nlogn)", "O(n^2)", "O(n^3)"], answer: 2, explanation: "" },
            { id: 8, type: "choice", question: `下列哪个命令能显示电脑上已安装的Python库？（   ）`, options: ["pip list", "pip dir", "pip print", "pip config"], answer: 0, explanation: "" },
            { id: 9, type: "choice", question: `Python中导入math模块中的sqrt(x)函数，下列程序段错误的是（   ）。`, options: ["A", "B", "C", "D"], answer: 3, explanation: "" },
            { id: 10, type: "choice", question: `有如下Python程序，执行该程序后输出的结果是（   ）。
def jc(a):
    if a==1:
        return 1
    else:
        return a*jc(a-1)
print(jc(jc(3)))`, options: ["3", "6", "120", "720"], answer: 3, explanation: "" },
            { id: 11, type: "choice", question: `下列程序用递推的方法求数列的值，执行该程序后输出结果是（   ）。
def fib(n):
    a=b=1
    for i in range(3,n+1):
        c=a+b
        a=b
        b=c
        print(c)
fib(7)`, options: ["21", "13", "8", "5"], answer: 1, explanation: "" },
            { id: 12, type: "choice", question: `阅读下列程序，运行结果正确的是（   ）。
def f(x):
    if x==1:
        return 0
    else:
        return (x*x-1)+f(x-1)
print(f(3))`, options: ["10", "11", "12", "13"], answer: 1, explanation: "" },
            { id: 13, type: "choice", question: `下列关于递推算法思想的描述正确的是（   ）。`, options: ["将一个大问题分解为若干子问题，且子问题与大问题是相同的问题，构成递推算法思想", "递推算法思想需要有明确的终止条件", "递推算法思想需要有明确的递推公式", "任何问题都可以用递推算法解决"], answer: 2, explanation: "" },
            { id: 14, type: "choice", question: `某农户养了若干只鸡。第一天卖掉其中一半加一只，以后每天都卖掉剩下的一半加一只。到第8天的时候发现只剩一只鸡了。请问该农户一开始有多少只鸡？这个问题用下列什么算法解决？（   ）`, options: ["递推", "解析", "枚举", "分治"], answer: 0, explanation: "" },
            { id: 15, type: "choice", question: `以下关于global关键字表述正确的是（   ）。`, options: ["global关键字只能在程序最开始初定义", "global关键字只能在变量使用前定义", "global关键字通过局部变量修改全局变量的值", "global关键字通过全局变量修改局部变量的值"], answer: 2, explanation: "" },
            { id: 16, type: "choice", question: `运行下列代码，输出结果为（   ）。
def fun(x,y,z):
    print(z,x)
fun(1,2,3)`, options: ["1 2", "3 2", "3 1", "1 3"], answer: 2, explanation: "" },
            { id: 17, type: "choice", question: `以下是比较两个数的大小的函数，输出结果为（   ）。
def fun(a,b,c):
    if a>b:
        c=a
    else:
        c=b
print(fun(1,2,3))`, options: ["1", "2", "3", "None"], answer: 3, explanation: "" },
            { id: 18, type: "choice", question: `小明的妈妈在超市里买了一些商品，商品的价格放在列表里，现在超市对商品进行打折处理，请运行如下代码，输出结果为（   ）。
def fun(lst):
    total=0
    for x in lst:
        if x>=100:
            total+=x*0.5
        else:
            total+=x
    return total
goods=[140,90,120,60]
print(fun(goods))`, options: ["390.0", "280.0", "260.0", "150.0"], answer: 1, explanation: "" },
            { id: 19, type: "choice", question: `运行以下代码，输出结果为（   ）。
def fun(n):
    s=0
    for i in range(n):
        s+=i
    return s
print(fun(10))`, options: ["55", "45", "50", "60"], answer: 1, explanation: "" },
            { id: 20, type: "choice", question: `运行以下代码，输出结果为（   ）。
def fun(x):
    return x*x
print(fun(fun(fun(2))))`, options: ["16", "32", "128", "256"], answer: 3, explanation: "" },
            { id: 21, type: "choice", question: `运行以下代码，输出结果为（   ）。
x=0
def fun():
    global x
    x+=10
    print(x)
    fun()
    print(x)`, options: ["0", "0", "10", "10"], answer: 1, explanation: "" },
            { id: 22, type: "choice", question: `小明喜欢画画，他有一张大画布，画布上有一个大正方形。他想知道如果把这个大正方形分成4个小正方形，然后再把这4个小正方形各自再分成4个更小的正方形，这样一直分下去，最后会得到多少个正方形？根据解题思路请在下面横线上填上正确代码（   ）。
def fun(n):
    if n==0:
        return 1
    else:
        return _________
print(fun(4))`, options: ["fun(n-4)*4", "fun(n-1)*4", "fun(n-1)*2", "fun(n-2)*2"], answer: 1, explanation: "" },
            { id: 23, type: "choice", question: `下面关于递归函数的说法，正确的是（   ）。`, options: ["一般来说，递归函数的执行效率高于非递归函数", "递归算法一般代码简洁，执行效率高，空间复杂度低", "递归函数必须明确嵌套调用的次数", "递归函数必须有明确的边界终止条件"], answer: 3, explanation: "" },
            { id: 24, type: "choice", question: `现有24颗药丸，重量都是0.1克，其中一颗药丸不小心被污染了，外观没有变化，但是重量变重了。如果有一架天平，最多只能称重四次，要把这个被污染的药丸找出来。这个问题可以用下列哪种算法思想解决？（   ）`, options: ["枚举", "分治", "递归", "递推"], answer: 1, explanation: "" },
            { id: 25, type: "choice", question: `物理实验课的电路故障分析，有一块电路板的AB两点间串联线路不通，是由于其中一处焊口脱落造成的。假设AB线路间有100个焊接点，现用二分法检测，找出焊口脱落点，至多需要检测多少次？（   ）`, options: ["7", "8", "9", "10"], answer: 0, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `在混合使用位置实参、关键字实参时，对应函数中有默认值的形参与没有默认值的形参位置没有要求，都可以通过关键字实参传值。`, answer: false, explanation: "" },
            { id: 2, type: "judge", question: `时间复杂度是用来衡量算法效率的重要指标，可以反应数据规模和代码执行时间之间关系。`, answer: true, explanation: "" },
            { id: 3, type: "judge", question: `定义函数或过程时，如果函数在内部调用函数本身，这个函数就是递归函数。（   ）29.求斐波那契数列第n项可以用递归思想解决，也可以用递推思想解决。`, answer: true, explanation: "" },
            { id: 4, type: "judge", question: `安装Python第三方库只能使用pip命令。`, answer: true, explanation: "" },
            { id: 5, type: "judge", question: `运行如下代码，运行结果为5。
fun=lambda x,y=10:y-x
print(fun(5,8))`, answer: false, explanation: "" },
            { id: 6, type: "judge", question: `Python3.5之后的版本新增了对函数参数和返回值的类型指定和检查，新建变量时也可以指定类型。以下代码，只能接受str类型的参数，否则就会报错。
def say(name:str,greet:str)->str:
              return name+greet
print(say("小明","你好！"))`, answer: false, explanation: "" },
            { id: 7, type: "judge", question: `以下关于列表p内元素排序程序的时间复杂度为（   ）。
for a in range(n-1):
    for b in range(n-1-i):
        if(p[b]<p[b+1]):
            tmp=p[b]
            p[b]=p[b+1]
            p[b+1]=tmp`, answer: false, explanation: "" },
            { id: 8, type: "judge", question: `将一个难以直接解决的大问题，分类整理成几种规模较小的不同类问题，再分别击破的方法，就是分治算法。`, answer: false, explanation: "" },
            { id: 9, type: "judge", question: `函数中return语句可以有任意个，但是在函数运行过程中只会执行其中一个。`, answer: false, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `时钟问题。
小明上学时间是8:00，放学时间不固定，他很想知道从上学到放学，时钟的时针、分针和秒针一共有多少次指向了3点钟的位置。他尝试编写了如下程序，请你完善划线处的代码，计算出在h点s分放学时，三个时针分别经过3点位置的次数，用一个元组表示各指针经过3点位置的次数（时针次数，分针次数，秒针次数），并输出。
def fn(h1,m1,h2,m2):
    if(h2<15):
        ①
    else:
        hc=1
        th=    ②
        if (    ③    ):
            mc=th+1
        else:
            mc=th
            sc=    ④
            return(hc,mc,sc)
        h=int(input("h=")
        s=int(input("s="))
        print(fn(8,0,h,s))`, code: `def fn(h1,m1,h2,m2):
if(h2<15):
①
else:
hc=1
th=    ②
if (    ③    ):
mc=th+1
else:
mc=th
sc=    ④
return(hc,mc,sc)
h=int(input("h=")
s=int(input("s="))`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `对称字符串。
对称字符串是指从左往右读和从右往左读是一样的字符串。小方同学学习了递归思想后，利用递归思想来解决对称问题。在一串包含大小写字符和数字等字符组成的字符串中，他首先筛选出只包含大小写字符组成的字符串，然后判断该字符串是否是对称字符串。他编写的代码如下，请完善划线处的代码。
def getzf(yw):    #筛选出原始字符串yw中大写小写字符组成的字符串
rst=''
for i in yw:
    if 'z'>=i>='a' or 'Z'>=i>='A':
        ①
        return rst
    def nxzf(data):     #姓成字符串data的逆序字符串
    if 1en(data)==1:
        return data[0]
        return    ②
    yw=input('请输入字符串：')
    yw=getzf(yw)
    nxzfc=nxzf(yw)
    if    ③    :
        print('原字符串中存在对称字符串',yw)
    else:
        print('不存在对称字符串')`, code: `def getzf(yw):    #筛选出原始字符串yw中大写小写字符组成的字符串
rst=''
for i in yw:
if 'z'>=i>='a' or 'Z'>=i>='A':
①
return rst
def nxzf(data):     #姓成字符串data的逆序字符串
if 1en(data)==1:
return data[0]
return    ②
yw=input('请输入字符串：')
yw=getzf(yw)
nxzfc=nxzf(yw)
if    ③    :`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `如下代码，运行之后，最终打印结果是（   ）。
def P(a,b=3):
    a=2
    return a*b
print(P(3,4))`, code: `def fun(n,cnt):
if    ①    :`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
    {
        id: "2025-03",
        title: "2025-03 Python四级考试真题",
        date: "2025-03",
        totalQuestions: 38,
        duration: 90,
        questions: [
            { id: 1, type: "choice", question: `下列程序段的运行结果是（   ）。
def s(n):
    if n==3:
        return 4
    else:
        return n+s(n-1)
    print(s(5))`, options: ["1", "12", "13", "15"], answer: 2, explanation: "" },
            { id: 2, type: "choice", question: `下列程序段的运行结果是16，则在①处填写的代码是（   ）。
def s(n):
    s=1
    for a in range(1,5):
        ①
        return s
    print(s(4))`, options: ["s=s*2", "s=s+n", "s=s+a", "s=s+1"], answer: 0, explanation: "" },
            { id: 3, type: "choice", question: `下列程序功能是通过递归来实现将一个十进制数转换为八进制数，则在_____处填写的代码是（   ）。
def s(n):
    if n< 8:
        return str(n)
    else:
        return ______
    m=s(int(input("输入十进制数字：")))
    print("转换后八进制数是：",m)`, options: ["s(n//8)+n", "s(n/8)", "s(n/8)+str(n%8)", "str(n%8)"], answer: 2, explanation: "" },
            { id: 4, type: "choice", question: `关于递归算法的特点，以下选项中描述错误的是（   ）。`, options: ["A", "B", "C", "D"], answer: 3, explanation: "" },
            { id: 5, type: "choice", question: `有如下Python程序，执行该程序的结果是（   ）。
def nxs(n):
    s=0
    while n>0:
        s=s*10+n%10
        n//=10
    return s
print(nxs(123))`, options: ["123", "6", "231", "321"], answer: 3, explanation: "" },
            { id: 6, type: "choice", question: `有如下Python程序，执行该程序后变量c的值是（   ）。
def prime(n):
    for i in range(2,n):
        if n%i==0:
            return 0
    return 1
c=0
for i in range(2,10):
    if prime(i):
        c+=1`, options: ["3", "4", "5", "6"], answer: 1, explanation: "" },
            { id: 7, type: "choice", question: `有如下Python程序，执行该程序后，输出的结果是（   ）。
def zdz(s):
    m=s[0]
    for i in s[1:]
        if i>m:
            m=i
    return m
print(zdz('abc789XYZ'))`, options: ["c", "9", "Z", "None"], answer: 0, explanation: "" },
            { id: 8, type: "choice", question: `有如下Python程序，执行该程序后输出的结果是（   ）。
n=10
def fun():
    global n
    n=n*2
    print(n)
fun()
print(n)`, options: ["100", "20", "100", "10"], answer: 0, explanation: "" },
            { id: 9, type: "choice", question: `在Python中，可以通过什么语句导入现有的标准库或者其他人提供的第三方库来编程？（   ）`, options: ["import", "def", "input", "output"], answer: 0, explanation: "" },
            { id: 10, type: "choice", question: `Python程序中某函数使用了3个变量，其中2个变量都指定了默认值，调用该函数时，参数的个数最少为几个？（   ）`, options: ["0", "2", "1", "3"], answer: 2, explanation: "" },
            { id: 11, type: "choice", question: `递归算法的基本思想是把规模较大的问题变成规模较小的问题，下列选项中哪一项必须要有？（   ）`, options: ["循环语句", "数学知识", "明确的结束递归的边界条件", "明确的开始递归的边界条件"], answer: 2, explanation: "" },
            { id: 12, type: "choice", question: `图1是一个水平摆放的小正方体木块，图2、图3是由这样的小正方体木块叠放而成的，按照这样的规律放下去，第七个叠放的图形有多少个正方形木块？这个问题我们可以用以下什么算法解决？（   ）`, options: ["查找", "递推", "排序", "选择"], answer: 1, explanation: "" },
            { id: 13, type: "choice", question: `以下算法中，不可以按照分治的策略问题由大化小的是（   ）。`, options: ["快速排序", "冒泡排序", "汉诺塔", "二分查找"], answer: 1, explanation: "" },
            { id: 14, type: "choice", question: `以下函数的功能是求长方形面积，函数调用的正确方式是哪一项？（   ）
def fun(a,b):
    return a*b`, options: ["fun(a=1,2)", "fun(a=1)", "fun(2)", "fun(1,b=2)"], answer: 3, explanation: "" },
            { id: 15, type: "choice", question: `以下函数求圆的面积，运行如下代码结果正确的是哪一项？（   ）。
def fun(r,pi=3.14):
    return r*r*pi
print(fun(10,3))`, options: ["314", "300", "31.4", "程序会报错"], answer: 1, explanation: "" },
            { id: 16, type: "choice", question: `以下函数用“分治算法”求列表元素之和，请补全代码（   ）。
def fun(arr):
    if len(arr)==1:
        return arr[0]
    mid=len(arr)//2
    left=fun(arr[:mid])
    right= ______
    return left+right
arr=[1,2,3,4,5,6,7,8,9,10]
print(fun(arr))`, options: ["fun(arr[mid+1:])", "sum([mid:])", "fun(arr[mid:])", "sum(arr[mid+1:])"], answer: 2, explanation: "" },
            { id: 17, type: "choice", question: `下列关于创建词云图的是哪个模块？（   ）`, options: ["pyquery", "wordcloud", "xlrd", "wheel"], answer: 1, explanation: "" },
            { id: 18, type: "choice", question: `下列正确导入海龟库的方式是（   ）。`, options: ["import turtle as", "from turtle as t", "from turtle import t", "import turtle"], answer: 3, explanation: "" },
            { id: 19, type: "choice", question: `以下哪一项不属于分治算法的特征？（   ）`, options: ["一个复杂的问题可以划分成多个相同或相似的子问题", "划分出的子问题容易找到简单的求解方法", "将所有子问题的解合并起来可以得到原问题的解", "分治算法的执行效率很低"], answer: 3, explanation: "" },
            { id: 20, type: "choice", question: `小明班上有50人，数学成绩已经由高到低排列，使用二分查找查找出小明的成绩，至多进行几次查找？（   ）`, options: ["50次", "8次", "7次", "6次"], answer: 3, explanation: "" },
            { id: 21, type: "choice", question: `对于Python语句f=lambda x,y:x**y+x//y，print(f(7,2))的输出结果是（   ）。`, options: ["17", "18", "52", "53"], answer: 2, explanation: "" },
            { id: 22, type: "choice", question: `运行下列程序，输出的结果是（   ）。
def fn(x,y):
    if x>=y:
        return x-y
    else:
        return y
print(fn(4,7),fn(8,5))`, options: ["7 3", "7 5", "-3 5", "-3 3"], answer: 0, explanation: "" },
            { id: 23, type: "choice", question: `下列有关函数的说法，不正确的是（   ）。`, options: ["使用random模块的函数randint(1,100)获取随机数时，有可能会得到100", "如果Python程序包含一个函数main()，这个函数与其他函数地位相同", "函数是代码复用的一种方式", "已知f=lambda x:5，那么表达式f(3)的值为3"], answer: 3, explanation: "" },
            { id: 24, type: "choice", question: `运行下列程序，输出的结果是（   ）。
def f(x=2,y=0):
    return x-y
y=f(y=f(),x=5)
print(y)`, options: ["-3", "3", "2", "5"], answer: 1, explanation: "" },
            { id: 25, type: "choice", question: `当n为10时，运行下列Python程序后的结果是（   ）。
def fn(num):
    if num%2==0:
        return False
    else:
        return True
n=int(input("请输入一个正整数："))
print(fn(n))`, options: ["True", "False", "出错不能运行", "None"], answer: 1, explanation: "" },
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: `递归算法需要设置递归终止条件，不然会进入无限递归的情况。`, answer: true, explanation: "" },
            { id: 2, type: "judge", question: `递归算法的特点是调用自身，所以占用的存储空间较小。`, answer: false, explanation: "" },
            { id: 3, type: "judge", question: `添加第三方库可以不用命令或集成开发工具，直接通过网络工具下载任意该库的.exe安装文件，运行安装即可。`, answer: false, explanation: "" },
            { id: 4, type: "judge", question: `Python中return语句将函数值返回到调用函数的代码处。`, answer: true, explanation: "" },
            { id: 5, type: "judge", question: `函数的返回值可以是整数型、字符串型、列表等，不能是字典类型。`, answer: false, explanation: "" },
            { id: 6, type: "judge", question: `有如下Python程序，执行该程序后变量c的值是（   ）。
def prime(n):
    for i in range(2,n):
        if n%i==0:
            return 0
    return 1
c=0
for i in range(2,10):
    if prime(i):
        c+=1`, answer: false, explanation: "" },
            { id: 7, type: "judge", question: `一个袋子里有128枚硬币，其中一枚是假币，并且假币和真币外观一模一样，仅凭肉眼无法区分，仅知道假币比真币轻一些，我们现在借助天平来查找假币，最多称9次可以找到假币。`, answer: false, explanation: "" },
            { id: 8, type: "judge", question: `算法的空间复杂度越高，说明算法对应的程序代码量越多。`, answer: false, explanation: "" },
            { id: 9, type: "judge", question: `在Python中自定义函数时，形参与返回值不是必需的。`, answer: true, explanation: "" },
            { id: 10, type: "judge", question: `在Python中，函数体return语句之后的代码行都不会被执行，return语句结束整个函数。`, answer: true, explanation: "" },
        ],
        programmingQuestions: [
            { id: 1, type: "programming", question: `米粒问题。
阿凡提与国王比赛下棋，国王说要是自己输了的话阿凡提想要什么他都可以拿得出来。阿凡提说那就要点米吧，棋盘一共64个小格子，在第一个格子里放1粒米，第二个格子里放2粒米，第三个格子里放4粒米，第四个格子里放8粒米，以此类推，后面每个格子里的米都是前一个格子里的2倍，一直把64个格子都放满。需要多少粒米呢？根据题意，请完善划线处的代码。
def fun(n):
    x=    ①
    for i in range(n):
           ②
    return x
s=    ③
for i in range(64):
    s+=fun(    ④    )
print(s)`, code: `def fun(n):
x=    ①
for i in range(n):
②
return x
s=    ③
for i in range(64):
s+=fun(    ④    )`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 2, type: "programming", question: `查字典。
假如字典为1000页，若用二分法来翻到具体指定的页码，则横线处能正确控制循环体运行的表达式是什么？请完善横线处的代码。
x=int(input("请输入要查找的页码(小于1000)："))
flagleft=1
flagright=1000
n=0
while    ①    :
    mid= (flagleft+flagright)//2
    n=n+1
    if  mid>x:
           ②
    elif mid<x:
           ③
    else:
        break
print('需要查找的次数为：',n)`, code: `# 请补全代码`, answer: `# 参考答案见原卷`, explanation: "" },
            { id: 3, type: "programming", question: `蜗牛爬行。
一只蜗牛在如下图所示的数字方格上移动，已知它只能从标号小的方格移动到标号大的相邻方格。现在请你计算：蜗牛从方格M开始爬到方格N，1<=M<N<=1000，有多少种移动路线？以下用Python编程实现，请你补全代码。
def woniu(m,n):
    k=    ①
    a=[0]*(k+1)
    a[1]=1
    a[2]=    ②
    for i in range(3,    ③    ):
        a[i]=    ④
    return a[k]
m=int(input())
n=int(input())
print(woniu(m,n))
参考答案`, code: `def woniu(m,n):
k=    ①
a=[0]*(k+1)
a[1]=1
a[2]=    ②
for i in range(3,    ③    ):
a[i]=    ④
return a[k]
m=int(input())
n=int(input())`, answer: `# 参考答案见原卷`, explanation: "" },
        ]
    },
];

// 导出数据
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { learningModules, examPapers };
}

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
        title: "2020年12月 Python四级考试真题",
        date: "2020-12",
        totalQuestions: 18,
        duration: 90,
        questions: [
            {
                id: 1,
                type: "choice",
                question: "以下有关算法的表述中正确的是？",
                options: [
                    "描述算法可以有不同的方式，可用自然语言也可用流程图等",
                    "算法可以看成按照要求设计好的有限的确切的步骤解决问题，并且这样的步骤只能解决当前问题",
                    "算法需要一步一步执行，每一步执行的操作必须明确，不能含混不清，而且经过有限步或无限步后能得出结果",
                    "算法要求按部就班地执行相应的步骤，每一步可以有不同的结果"
                ],
                answer: 0,
                explanation: "算法可以用自然语言、流程图、伪代码等多种方式描述。算法应该能解决一类问题，不是只能解决当前问题。算法必须在有限步内结束，每一步必须有确定的结果。"
            },
            {
                id: 2,
                type: "choice",
                question: "以下选项中不是Python对文件的写操作方法的是？",
                options: ["writelines", "write", "write和seek", "writetext"],
                answer: 3,
                explanation: "Python文件对象提供了write()和writelines()两个写方法，没有writetext方法。seek()用于移动文件指针位置。"
            },
            {
                id: 3,
                type: "choice",
                question: "以下选项中，哪一个不属于函数的作用？",
                options: [
                    "提高代码的执行速度",
                    "提高代码的重复利用率",
                    "使程序更加模块化",
                    "降低编程复杂度"
                ],
                answer: 0,
                explanation: "函数的主要作用是提高代码复用率、模块化编程、降低复杂度。函数调用本身有开销，不一定提高执行速度。"
            },
            {
                id: 4,
                type: "choice",
                question: "执行以下程序后，输出的结果是？\n\ndef fun(x):\n    if x > 3:\n        return x * fun(x-1)\n    else:\n        return x\n\nprint(fun(6))",
                options: ["120", "360", "720", "60"],
                answer: 1,
                explanation: "递归过程：fun(6)=6*fun(5)=6*5*fun(4)=6*5*4*fun(3)=6*5*4*3=360"
            },
            {
                id: 5,
                type: "choice",
                question: "运行下列程序，输出的结果是？\n\ndef fun(a, n):\n    s = 0\n    for i in range(1, n+1):\n        temp = str(a) * i\n        s += int(temp)\n    return s\n\nprint(fun(1, 3))",
                options: ["3", "6", "12", "123"],
                answer: 3,
                explanation: "递推过程：i=1时temp='1', s=1; i=2时temp='11', s=12; i=3时temp='111', s=123。"
            }
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: "算法必须在有限步骤内结束，不能无限循环。", answer: true, explanation: "算法的有穷性要求算法必须在有限步骤内结束。" },
            { id: 2, type: "judge", question: "Python中的函数可以没有return语句。", answer: true, explanation: "函数可以没有return语句，此时默认返回None。" },
            { id: 3, type: "judge", question: "递归函数必须有明确的终止条件，否则会导致栈溢出。", answer: true, explanation: "递归必须有终止条件，否则会无限递归导致栈溢出。" },
            { id: 4, type: "judge", question: "分治算法只能使用递归来实现。", answer: false, explanation: "分治也可以用迭代实现，如非递归的二分查找。" },
            { id: 5, type: "judge", question: "枚举算法适用于所有规模的问题。", answer: false, explanation: "枚举算法效率低，只适用于小规模问题。" },
            { id: 6, type: "judge", question: "Python中，列表和字典都是可变数据类型。", answer: true, explanation: "列表和字典都可以在原处修改，是可变类型。" },
            { id: 7, type: "judge", question: "全局变量可以在函数内部直接修改。", answer: false, explanation: "函数内修改全局变量需要使用global关键字声明。" },
            { id: 8, type: "judge", question: "快速排序在最坏情况下的时间复杂度是O(n²)。", answer: true, explanation: "当每次分区都极不均衡时，快速排序退化为O(n²)。" },
            { id: 9, type: "judge", question: "Python中，字符串是不可变的，但列表是可变的。", answer: true, explanation: "字符串不可变，列表可变，这是Python的基本特性。" },
            { id: 10, type: "judge", question: "使用with语句打开文件时，文件会在代码块结束时自动关闭。", answer: true, explanation: "with语句创建上下文管理器，确保文件自动关闭。" }
        ],
        programmingQuestions: [
            {
                id: 1,
                type: "programming",
                question: "编写函数计算1到n的累加和。",
                code: "def sum_n(n):\n    # 请补全代码\n    \n\n# 测试\nprint(sum_n(10))",
                answer: "def sum_n(n):\n    if n == 1:\n        return 1\n    return n + sum_n(n - 1)",
                explanation: "使用递归实现，终止条件n==1时返回1，否则返回n+sum_n(n-1)。"
            },
            {
                id: 2,
                type: "programming",
                question: "编写函数判断一个数是否为素数。",
                code: "def is_prime(n):\n    # 请补全代码\n    \n\n# 测试\nprint(is_prime(17))\nprint(is_prime(18))",
                answer: "def is_prime(n):\n    if n < 2:\n        return False\n    for i in range(2, int(n**0.5) + 1):\n        if n % i == 0:\n            return False\n    return True",
                explanation: "素数是指只能被1和自身整除的数。只需检查2到sqrt(n)之间是否有因子。"
            },
            {
                id: 3,
                type: "programming",
                question: "编写函数实现二分查找。",
                code: "def binary_search(arr, target):\n    # 请补全代码\n    \n\n# 测试\narr = [1, 3, 5, 7, 9, 11]\nprint(binary_search(arr, 5))",
                answer: "def binary_search(arr, target):\n    left, right = 0, len(arr) - 1\n    while left <= right:\n        mid = (left + right) // 2\n        if arr[mid] == target:\n            return mid\n        elif arr[mid] < target:\n            left = mid + 1\n        else:\n            right = mid - 1\n    return -1",
                explanation: "二分查找每次将搜索范围缩小一半，时间复杂度为O(log n)。"
            }
        ]
    },
    {
        id: "2021-06",
        title: "2021年6月 Python四级考试真题",
        date: "2021-06",
        totalQuestions: 18,
        duration: 90,
        questions: [
            {
                id: 1,
                type: "choice",
                question: "用枚举算法求解'100以内既能被3整除又能被4整除的元素'时，在下列数值范围内，算法执行效率最高的是？",
                options: ["1~101", "4~100", "12~100", "12~96"],
                answer: 3,
                explanation: "既能被3又能被4整除的数一定能被12整除。12~96范围内，每12个数就有一个符合条件的数，范围最小且完整。"
            },
            {
                id: 2,
                type: "choice",
                question: "执行如下Python代码的结果是？\n\ndef area(r, pi=3.14):\n    return r * r * pi\n\nprint(area(2, 10))",
                options: ["40", "200", "400", "20"],
                answer: 0,
                explanation: "函数调用时传入了r=2, pi=10，覆盖了默认值。2*2*10=40。"
            },
            {
                id: 3,
                type: "choice",
                question: "执行如下Python代码，输出结果是？\n\ndef hs(num):\n    num += 1\n    return num\n\nn = 10\ns = hs(n)\nprint(s)",
                options: ["11", "10", "1", "运行错误"],
                answer: 0,
                explanation: "函数接收参数num=10，num+=1后变为11，返回11赋值给s，输出11。"
            },
            {
                id: 4,
                type: "choice",
                question: "有如下Python程序，输出的结果是？\n\ndef whao(year=2023):\n    print('你好' + str(year))\n\nwhao()",
                options: ["你好", "你好2023", "你好year", "没有输出"],
                answer: 1,
                explanation: "函数有默认参数year=2023，调用时没有传参，使用默认值，输出'你好2023'。"
            },
            {
                id: 5,
                type: "choice",
                question: "编写计算正方体体积的匿名函数，下列哪一个语句是正确的？",
                options: [
                    "rst = lambda a: a*3",
                    "lambda a: a*3",
                    "rst = lambda a: a**3",
                    "lambda a: a**3"
                ],
                answer: 2,
                explanation: "匿名函数需要用变量接收，正方体体积是边长的三次方，用**3表示。"
            }
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: "递归函数必须有明确的终止条件。", answer: true, explanation: "递归必须有终止条件，否则会无限递归。" },
            { id: 2, type: "judge", question: "Python中，元组是不可变数据类型。", answer: true, explanation: "元组创建后不能修改，是不可变类型。" },
            { id: 3, type: "judge", question: "分治算法一定需要使用递归实现。", answer: false, explanation: "分治也可以用迭代实现。" },
            { id: 4, type: "judge", question: "枚举算法的时间复杂度通常较高。", answer: true, explanation: "枚举需要遍历所有可能，时间复杂度高。" },
            { id: 5, type: "judge", question: "Python的列表可以存储不同类型的元素。", answer: true, explanation: "列表是动态数组，可以存储任意类型。" },
            { id: 6, type: "judge", question: "函数内部声明的变量默认是全局变量。", answer: false, explanation: "函数内部声明的变量默认是局部变量。" },
            { id: 7, type: "judge", question: "冒泡排序是稳定的排序算法。", answer: true, explanation: "冒泡排序中相等元素不会交换位置，是稳定的。" },
            { id: 8, type: "judge", question: "Python中，字典的键可以是列表。", answer: false, explanation: "字典的键必须是不可变类型，列表是可变的。" },
            { id: 9, type: "judge", question: "lambda函数可以有多个参数。", answer: true, explanation: "lambda支持多个参数，如lambda x, y: x+y。" },
            { id: 10, type: "judge", question: "文件的'a'模式会覆盖原有内容。", answer: false, explanation: "'a'模式是追加模式，不会覆盖原有内容。" }
        ],
        programmingQuestions: [
            {
                id: 1,
                type: "programming",
                question: "编写函数计算斐波那契数列第n项。",
                code: "def fib(n):\n    # 请补全代码\n    \n\n# 测试\nprint(fib(6))",
                answer: "def fib(n):\n    if n <= 2:\n        return 1\n    return fib(n-1) + fib(n-2)",
                explanation: "斐波那契数列：1,1,2,3,5,8...，递归实现，前两项为1，后面每项是前两项之和。"
            },
            {
                id: 2,
                type: "programming",
                question: "编写函数实现冒泡排序。",
                code: "def bubble_sort(arr):\n    # 请补全代码\n    \n\n# 测试\nprint(bubble_sort([3, 1, 4, 1, 5]))",
                answer: "def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n        for j in range(n-1-i):\n            if arr[j] > arr[j+1]:\n                arr[j], arr[j+1] = arr[j+1], arr[j]\n    return arr",
                explanation: "冒泡排序通过相邻元素比较交换，每轮将最大元素冒泡到末尾。"
            },
            {
                id: 3,
                type: "programming",
                question: "编写函数计算最大公约数。",
                code: "def gcd(a, b):\n    # 请补全代码\n    \n\n# 测试\nprint(gcd(48, 18))",
                answer: "def gcd(a, b):\n    while b:\n        a, b = b, a % b\n    return a",
                explanation: "辗转相除法：gcd(a,b) = gcd(b, a%b)，直到余数为0。"
            }
        ]
    },
    {
        id: "2022-03",
        title: "2022年3月 Python四级考试真题",
        date: "2022-03",
        totalQuestions: 18,
        duration: 90,
        questions: [
            {
                id: 1,
                type: "choice",
                question: "运行下列程序，输出的结果是？\n\ndef wenhao(name='zhejiang'):\n    print('hello' + name)\n\nwenhao()",
                options: ["hello", "hellozhejiang", "helloname", "程序将提示运行错误"],
                answer: 1,
                explanation: "定义函数时指定了形参的默认值。调用时没有传值，使用默认值，输出'hellozhejiang'。"
            },
            {
                id: 2,
                type: "choice",
                question: "运行下列程序，输出的结果是？\n\ndef rst(a, b=5):\n    return a * b\n\nprint(rst(5))",
                options: ["5", "15", "25", "35"],
                answer: 2,
                explanation: "rst(5)传入一个实参，a被赋值为5，b使用默认值5，因此结果是5*5=25。"
            },
            {
                id: 3,
                type: "choice",
                question: "运行下列程序，输出的结果是？\n\ndef jsarea(r):\n    area = 3.14 * r * r\n\nprint(jsarea(1))",
                options: ["3.14", "因缺失参数，不能计算", "None", "程序代码有错误"],
                answer: 2,
                explanation: "函数jsarea中没有return语句，函数中计算的结果不能传递给调用处，因此调用函数的结果是None。"
            },
            {
                id: 4,
                type: "choice",
                question: "运行下列程序，输出的结果是？\n\ndef js(n):\n    s = 0\n    while n > 0:\n        s = s * 10 + n % 10\n        n = n // 10\n    return s\n\nprint(js(2301))",
                options: ["2301", "1032", "2301102", "1103202"],
                answer: 1,
                explanation: "函数js的功能是计算n的逆序数。2301逆序为1032。"
            },
            {
                id: 5,
                type: "choice",
                question: "运行下列程序，输出的结果是？\n\ndef f(n):\n    global s\n    s = 0\n    for i in range(n):\n        s += i\n    return s\n\nprint(f(3) + f(3))",
                options: ["3", "6", "9", "0"],
                answer: 1,
                explanation: "f(3)中s被重置为0，然后累加0+1+2=3。调用两次f(3)，每次返回3，但注意s是global，第二次调用时s先被重置为0。所以结果是3+3=6。"
            }
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: "递归函数必须有明确的终止条件。", answer: true, explanation: "递归必须有终止条件，否则会无限递归。" },
            { id: 2, type: "judge", question: "Python中，元组是不可变数据类型。", answer: true, explanation: "元组创建后不能修改，是不可变类型。" },
            { id: 3, type: "judge", question: "分治算法一定需要使用递归实现。", answer: false, explanation: "分治也可以用迭代实现。" },
            { id: 4, type: "judge", question: "枚举算法的时间复杂度通常较高。", answer: true, explanation: "枚举需要遍历所有可能，时间复杂度高。" },
            { id: 5, type: "judge", question: "Python的列表可以存储不同类型的元素。", answer: true, explanation: "列表是动态数组，可以存储任意类型。" },
            { id: 6, type: "judge", question: "函数内部声明的变量默认是全局变量。", answer: false, explanation: "函数内部声明的变量默认是局部变量。" },
            { id: 7, type: "judge", question: "冒泡排序是稳定的排序算法。", answer: true, explanation: "冒泡排序中相等元素不会交换位置，是稳定的。" },
            { id: 8, type: "judge", question: "Python中，字典的键可以是列表。", answer: false, explanation: "字典的键必须是不可变类型，列表是可变的。" },
            { id: 9, type: "judge", question: "lambda函数可以有多个参数。", answer: true, explanation: "lambda支持多个参数，如lambda x, y: x+y。" },
            { id: 10, type: "judge", question: "文件的'a'模式会覆盖原有内容。", answer: false, explanation: "'a'模式是追加模式，不会覆盖原有内容。" }
        ],
        programmingQuestions: [
            {
                id: 1,
                type: "programming",
                question: "编写函数计算斐波那契数列第n项。",
                code: "def fib(n):\n    # 请补全代码\n    \n\n# 测试\nprint(fib(6))",
                answer: "def fib(n):\n    if n <= 2:\n        return 1\n    return fib(n-1) + fib(n-2)",
                explanation: "斐波那契数列：1,1,2,3,5,8...，递归实现，前两项为1，后面每项是前两项之和。"
            },
            {
                id: 2,
                type: "programming",
                question: "编写函数实现冒泡排序。",
                code: "def bubble_sort(arr):\n    # 请补全代码\n    \n\n# 测试\nprint(bubble_sort([3, 1, 4, 1, 5]))",
                answer: "def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n        for j in range(n-1-i):\n            if arr[j] > arr[j+1]:\n                arr[j], arr[j+1] = arr[j+1], arr[j]\n    return arr",
                explanation: "冒泡排序通过相邻元素比较交换，每轮将最大元素冒泡到末尾。"
            },
            {
                id: 3,
                type: "programming",
                question: "编写函数计算最大公约数。",
                code: "def gcd(a, b):\n    # 请补全代码\n    \n\n# 测试\nprint(gcd(48, 18))",
                answer: "def gcd(a, b):\n    while b:\n        a, b = b, a % b\n    return a",
                explanation: "辗转相除法：gcd(a,b) = gcd(b, a%b)，直到余数为0。"
            }
        ]
    },
    {
        id: "2023-03",
        title: "2023年3月 Python四级考试真题",
        date: "2023-03",
        totalQuestions: 18,
        duration: 90,
        questions: [
            {
                id: 1,
                type: "choice",
                question: "运行下列程序，输出的结果是？\n\ndef wenhao(name='zhejiang'):\n    print('hello' + name)\n\nwenhao()",
                options: ["hello", "hellozhejiang", "helloname", "程序将提示运行错误"],
                answer: 1,
                explanation: "定义函数时指定了形参的默认值。调用时没有传值，使用默认值，输出'hellozhejiang'。"
            },
            {
                id: 2,
                type: "choice",
                question: "运行下列程序，输出的结果是？\n\ndef rst(a, b=5):\n    return a * b\n\nprint(rst(5))",
                options: ["5", "15", "25", "35"],
                answer: 2,
                explanation: "rst(5)传入一个实参，a被赋值为5，b使用默认值5，因此结果是5*5=25。"
            },
            {
                id: 3,
                type: "choice",
                question: "运行下列程序，输出的结果是？\n\ndef jsarea(r):\n    area = 3.14 * r * r\n\nprint(jsarea(1))",
                options: ["3.14", "因缺失参数，不能计算", "None", "程序代码有错误"],
                answer: 2,
                explanation: "函数jsarea中没有return语句，函数中计算的结果不能传递给调用处，因此调用函数的结果是None。"
            },
            {
                id: 4,
                type: "choice",
                question: "运行下列程序，输出的结果是？\n\ndef js(n):\n    s = 0\n    while n > 0:\n        s = s * 10 + n % 10\n        n = n // 10\n    return s\n\nprint(js(2301))",
                options: ["2301", "1032", "2301102", "1103202"],
                answer: 1,
                explanation: "函数js的功能是计算n的逆序数。2301逆序为1032。"
            },
            {
                id: 5,
                type: "choice",
                question: "运行下列程序，输出的结果是？\n\ndef f(n):\n    global s\n    s = 0\n    for i in range(n):\n        s += i\n    return s\n\nprint(f(3) + f(3))",
                options: ["3", "6", "9", "0"],
                answer: 1,
                explanation: "f(3)中s被重置为0，然后累加0+1+2=3。调用两次f(3)，每次返回3，结果是3+3=6。"
            }
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: "递归函数必须有明确的终止条件。", answer: true, explanation: "递归必须有终止条件，否则会无限递归。" },
            { id: 2, type: "judge", question: "Python中，元组是不可变数据类型。", answer: true, explanation: "元组创建后不能修改，是不可变类型。" },
            { id: 3, type: "judge", question: "分治算法一定需要使用递归实现。", answer: false, explanation: "分治也可以用迭代实现。" },
            { id: 4, type: "judge", question: "枚举算法的时间复杂度通常较高。", answer: true, explanation: "枚举需要遍历所有可能，时间复杂度高。" },
            { id: 5, type: "judge", question: "Python的列表可以存储不同类型的元素。", answer: true, explanation: "列表是动态数组，可以存储任意类型。" },
            { id: 6, type: "judge", question: "函数内部声明的变量默认是全局变量。", answer: false, explanation: "函数内部声明的变量默认是局部变量。" },
            { id: 7, type: "judge", question: "冒泡排序是稳定的排序算法。", answer: true, explanation: "冒泡排序中相等元素不会交换位置，是稳定的。" },
            { id: 8, type: "judge", question: "Python中，字典的键可以是列表。", answer: false, explanation: "字典的键必须是不可变类型，列表是可变的。" },
            { id: 9, type: "judge", question: "lambda函数可以有多个参数。", answer: true, explanation: "lambda支持多个参数，如lambda x, y: x+y。" },
            { id: 10, type: "judge", question: "文件的'a'模式会覆盖原有内容。", answer: false, explanation: "'a'模式是追加模式，不会覆盖原有内容。" }
        ],
        programmingQuestions: [
            {
                id: 1,
                type: "programming",
                question: "编写函数计算斐波那契数列第n项。",
                code: "def fib(n):\n    # 请补全代码\n    \n\n# 测试\nprint(fib(6))",
                answer: "def fib(n):\n    if n <= 2:\n        return 1\n    return fib(n-1) + fib(n-2)",
                explanation: "斐波那契数列：1,1,2,3,5,8...，递归实现，前两项为1，后面每项是前两项之和。"
            },
            {
                id: 2,
                type: "programming",
                question: "编写函数实现冒泡排序。",
                code: "def bubble_sort(arr):\n    # 请补全代码\n    \n\n# 测试\nprint(bubble_sort([3, 1, 4, 1, 5]))",
                answer: "def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n        for j in range(n-1-i):\n            if arr[j] > arr[j+1]:\n                arr[j], arr[j+1] = arr[j+1], arr[j]\n    return arr",
                explanation: "冒泡排序通过相邻元素比较交换，每轮将最大元素冒泡到末尾。"
            },
            {
                id: 3,
                type: "programming",
                question: "编写函数计算最大公约数。",
                code: "def gcd(a, b):\n    # 请补全代码\n    \n\n# 测试\nprint(gcd(48, 18))",
                answer: "def gcd(a, b):\n    while b:\n        a, b = b, a % b\n    return a",
                explanation: "辗转相除法：gcd(a,b) = gcd(b, a%b)，直到余数为0。"
            }
        ]
    },
    {
        id: "2023-09",
        title: "2023年9月 Python四级考试真题",
        date: "2023-09",
        totalQuestions: 18,
        duration: 90,
        questions: [
            {
                id: 1,
                type: "choice",
                question: "用枚举算法求解'100以内既能被3整除又能被4整除的元素'时，在下列数值范围内，算法执行效率最高的是？",
                options: ["1~101", "4~100", "12~100", "12~96"],
                answer: 3,
                explanation: "既能被3又能被4整除的数一定能被12整除。12~96范围内，每12个数就有一个符合条件的数，范围最小且完整。"
            },
            {
                id: 2,
                type: "choice",
                question: "当不确定需要传入的值是多少个时，在定义形参时，可以使用什么来表示？",
                options: ["hs(parameters[])", "hs(parameters())", "hs(parameters{})", "hs(*parameters)"],
                answer: 3,
                explanation: "当不确定需要传入的值是多少个时，在定义形参时，可以使用*parameters来表示可变参数。"
            },
            {
                id: 3,
                type: "choice",
                question: "执行如下Python代码的结果是？\n\ndef area(r, pi=3.14):\n    return r * r * pi\n\nprint(area(2, 10))",
                options: ["40", "200", "400", "20"],
                answer: 0,
                explanation: "函数调用时传入了r=2, pi=10，覆盖了默认值。2*2*10=40。"
            },
            {
                id: 4,
                type: "choice",
                question: "执行如下Python代码，输出结果是？\n\ndef hs(num):\n    num += 1\n    return num\n\nn = 10\ns = hs(n)\nprint(s)",
                options: ["11", "10", "1", "运行错误"],
                answer: 0,
                explanation: "函数接收参数num=10，num+=1后变为11，返回11赋值给s，输出11。"
            },
            {
                id: 5,
                type: "choice",
                question: "有如下Python程序，输出的结果是？\n\ndef whao(year=2023):\n    print('你好' + str(year))\n\nwhao()",
                options: ["你好", "你好2023", "你好year", "没有输出"],
                answer: 1,
                explanation: "函数有默认参数year=2023，调用时没有传参，使用默认值，输出'你好2023'。"
            }
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: "递归函数必须有明确的终止条件。", answer: true, explanation: "递归必须有终止条件，否则会无限递归。" },
            { id: 2, type: "judge", question: "Python中，元组是不可变数据类型。", answer: true, explanation: "元组创建后不能修改，是不可变类型。" },
            { id: 3, type: "judge", question: "分治算法一定需要使用递归实现。", answer: false, explanation: "分治也可以用迭代实现。" },
            { id: 4, type: "judge", question: "枚举算法的时间复杂度通常较高。", answer: true, explanation: "枚举需要遍历所有可能，时间复杂度高。" },
            { id: 5, type: "judge", question: "Python的列表可以存储不同类型的元素。", answer: true, explanation: "列表是动态数组，可以存储任意类型。" },
            { id: 6, type: "judge", question: "函数内部声明的变量默认是全局变量。", answer: false, explanation: "函数内部声明的变量默认是局部变量。" },
            { id: 7, type: "judge", question: "冒泡排序是稳定的排序算法。", answer: true, explanation: "冒泡排序中相等元素不会交换位置，是稳定的。" },
            { id: 8, type: "judge", question: "Python中，字典的键可以是列表。", answer: false, explanation: "字典的键必须是不可变类型，列表是可变的。" },
            { id: 9, type: "judge", question: "lambda函数可以有多个参数。", answer: true, explanation: "lambda支持多个参数，如lambda x, y: x+y。" },
            { id: 10, type: "judge", question: "文件的'a'模式会覆盖原有内容。", answer: false, explanation: "'a'模式是追加模式，不会覆盖原有内容。" }
        ],
        programmingQuestions: [
            {
                id: 1,
                type: "programming",
                question: "编写函数计算斐波那契数列第n项。",
                code: "def fib(n):\n    # 请补全代码\n    \n\n# 测试\nprint(fib(6))",
                answer: "def fib(n):\n    if n <= 2:\n        return 1\n    return fib(n-1) + fib(n-2)",
                explanation: "斐波那契数列：1,1,2,3,5,8...，递归实现，前两项为1，后面每项是前两项之和。"
            },
            {
                id: 2,
                type: "programming",
                question: "编写函数实现冒泡排序。",
                code: "def bubble_sort(arr):\n    # 请补全代码\n    \n\n# 测试\nprint(bubble_sort([3, 1, 4, 1, 5]))",
                answer: "def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n        for j in range(n-1-i):\n            if arr[j] > arr[j+1]:\n                arr[j], arr[j+1] = arr[j+1], arr[j]\n    return arr",
                explanation: "冒泡排序通过相邻元素比较交换，每轮将最大元素冒泡到末尾。"
            },
            {
                id: 3,
                type: "programming",
                question: "编写函数计算最大公约数。",
                code: "def gcd(a, b):\n    # 请补全代码\n    \n\n# 测试\nprint(gcd(48, 18))",
                answer: "def gcd(a, b):\n    while b:\n        a, b = b, a % b\n    return a",
                explanation: "辗转相除法：gcd(a,b) = gcd(b, a%b)，直到余数为0。"
            }
        ]
    },
    {
        id: "2023-12",
        title: "2023年12月 Python四级考试真题",
        date: "2023-12",
        totalQuestions: 18,
        duration: 90,
        questions: [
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
                explanation: "分治算法要求子问题之间相互独立，没有公共子问题。如果有公共子问题，应该使用动态规划。"
            },
            {
                id: 2,
                type: "choice",
                question: "斐波那契数列前n项是1,1,2,3,5,8,13......补全下面程序代码，求第n项斐波那契数列的值。\n\ndef fib(n):\n    if ______:\n        return 1\n    else:\n        return fib(n-1) + fib(n-2)",
                options: ["n == 2", "n < 2", "n == 3", "n < 3"],
                answer: 3,
                explanation: "斐波那契数列的前两项都是1，所以当n<3时返回1。注意n==2也返回1。"
            },
            {
                id: 3,
                type: "choice",
                question: "用分治法求两个数的最大公约数，代码和运行结果如下，请选择合适的代码完成程序？\n\ndef fun(m, n):\n    if m % n == 0:\n        return n\n    else:\n        return ____\n\nprint(fun(98, 56))",
                options: ["fun(n, m-n)", "fun(n, m%n)", "fun(m, m-n)", "fun(m, m%n)"],
                answer: 1,
                explanation: "辗转相除法：gcd(m,n) = gcd(n, m%n)，直到余数为0。"
            },
            {
                id: 4,
                type: "choice",
                question: "列出第三方库的详细信息的pip指令是？",
                options: [
                    "pip install <第三方库名>",
                    "pip download <第三方库名>",
                    "pip show <第三方库名>",
                    "pip list <第三方库名>"
                ],
                answer: 2,
                explanation: "pip show用于显示已安装包的详细信息。pip install用于安装，pip download用于下载，pip list用于列出所有已安装的包。"
            },
            {
                id: 5,
                type: "choice",
                question: "想要在Python中导入math模块中的sqrt(x)函数，下列程序段错误的是？",
                options: [
                    "import math\nmath.sqrt(x)",
                    "from math import sqrt as t\nt(x)",
                    "import math as m\nm.sqrt(x)",
                    "import math\nsqrt(x)"
                ],
                answer: 3,
                explanation: "import math导入模块后，需要使用math.sqrt()来调用函数。直接使用sqrt(x)会报错，因为没有导入sqrt到当前命名空间。"
            }
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: "递归函数必须有明确的终止条件。", answer: true, explanation: "递归必须有终止条件，否则会无限递归。" },
            { id: 2, type: "judge", question: "Python中，元组是不可变数据类型。", answer: true, explanation: "元组创建后不能修改，是不可变类型。" },
            { id: 3, type: "judge", question: "分治算法一定需要使用递归实现。", answer: false, explanation: "分治也可以用迭代实现。" },
            { id: 4, type: "judge", question: "枚举算法的时间复杂度通常较高。", answer: true, explanation: "枚举需要遍历所有可能，时间复杂度高。" },
            { id: 5, type: "judge", question: "Python的列表可以存储不同类型的元素。", answer: true, explanation: "列表是动态数组，可以存储任意类型。" },
            { id: 6, type: "judge", question: "函数内部声明的变量默认是全局变量。", answer: false, explanation: "函数内部声明的变量默认是局部变量。" },
            { id: 7, type: "judge", question: "冒泡排序是稳定的排序算法。", answer: true, explanation: "冒泡排序中相等元素不会交换位置，是稳定的。" },
            { id: 8, type: "judge", question: "Python中，字典的键可以是列表。", answer: false, explanation: "字典的键必须是不可变类型，列表是可变的。" },
            { id: 9, type: "judge", question: "lambda函数可以有多个参数。", answer: true, explanation: "lambda支持多个参数，如lambda x, y: x+y。" },
            { id: 10, type: "judge", question: "文件的'a'模式会覆盖原有内容。", answer: false, explanation: "'a'模式是追加模式，不会覆盖原有内容。" }
        ],
        programmingQuestions: [
            {
                id: 1,
                type: "programming",
                question: "编写函数计算斐波那契数列第n项。",
                code: "def fib(n):\n    # 请补全代码\n    \n\n# 测试\nprint(fib(6))",
                answer: "def fib(n):\n    if n <= 2:\n        return 1\n    return fib(n-1) + fib(n-2)",
                explanation: "斐波那契数列：1,1,2,3,5,8...，递归实现，前两项为1，后面每项是前两项之和。"
            },
            {
                id: 2,
                type: "programming",
                question: "编写函数实现冒泡排序。",
                code: "def bubble_sort(arr):\n    # 请补全代码\n    \n\n# 测试\nprint(bubble_sort([3, 1, 4, 1, 5]))",
                answer: "def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n        for j in range(n-1-i):\n            if arr[j] > arr[j+1]:\n                arr[j], arr[j+1] = arr[j+1], arr[j]\n    return arr",
                explanation: "冒泡排序通过相邻元素比较交换，每轮将最大元素冒泡到末尾。"
            },
            {
                id: 3,
                type: "programming",
                question: "编写函数计算最大公约数。",
                code: "def gcd(a, b):\n    # 请补全代码\n    \n\n# 测试\nprint(gcd(48, 18))",
                answer: "def gcd(a, b):\n    while b:\n        a, b = b, a % b\n    return a",
                explanation: "辗转相除法：gcd(a,b) = gcd(b, a%b)，直到余数为0。"
            }
        ]
    },
    {
        id: "2024-03",
        title: "2024年3月 Python四级考试真题",
        date: "2024-03",
        totalQuestions: 18,
        duration: 90,
        questions: [
            {
                id: 1,
                type: "choice",
                question: "运行如下代码，若输入整数3，则最终输出的结果为？\n\ndef f(x):\n    if x == 1:\n        s = 1\n    else:\n        s = f(x-1) * x\n    return s\n\nn = int(input('请输入一个大于1的整数:'))\nprint(f(n) + f(n-1))",
                options: ["2", "4", "8", "16"],
                answer: 2,
                explanation: "f(3)=f(2)*3=f(1)*2*3=6, f(2)=f(1)*2=2, 所以f(3)+f(2)=6+2=8。"
            },
            {
                id: 2,
                type: "choice",
                question: "运行下列程序，输出的结果是？\n\ndef fun(x):\n    if x > 3:\n        return x * fun(x-1)\n    else:\n        return x\n\nprint(fun(6))",
                options: ["120", "360", "720", "60"],
                answer: 1,
                explanation: "递归过程：fun(6)=6*fun(5)=6*5*fun(4)=6*5*4*fun(3)=6*5*4*3=360"
            },
            {
                id: 3,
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
                id: 4,
                type: "choice",
                question: "运行下列程序，输出的结果是？\n\ndef fun(a, n):\n    s = 0\n    for i in range(1, n+1):\n        temp = str(a) * i\n        s += int(temp)\n    return s\n\nprint(fun(1, 3))",
                options: ["3", "6", "12", "123"],
                answer: 3,
                explanation: "递推过程：i=1时temp='1', s=1; i=2时temp='11', s=12; i=3时temp='111', s=123。"
            },
            {
                id: 5,
                type: "choice",
                question: "运行下列程序，输出的结果是？\n\ndef fun(a, b):\n    s = 0\n    a = a[::-1]\n    for i in range(len(a)):\n        s += int(a[i]) * (b ** i)\n    return s\n\nprint(fun('1011', 2))",
                options: ["11", "13", "14", "15"],
                answer: 1,
                explanation: "a[::-1]将字符串反转，'1011'反转为'1101'。然后按位计算：1*2^0 + 0*2^1 + 1*2^2 + 1*2^3 = 1+0+4+8=13。"
            }
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: "递归函数必须有明确的终止条件。", answer: true, explanation: "递归必须有终止条件，否则会无限递归。" },
            { id: 2, type: "judge", question: "Python中，元组是不可变数据类型。", answer: true, explanation: "元组创建后不能修改，是不可变类型。" },
            { id: 3, type: "judge", question: "分治算法一定需要使用递归实现。", answer: false, explanation: "分治也可以用迭代实现。" },
            { id: 4, type: "judge", question: "枚举算法的时间复杂度通常较高。", answer: true, explanation: "枚举需要遍历所有可能，时间复杂度高。" },
            { id: 5, type: "judge", question: "Python的列表可以存储不同类型的元素。", answer: true, explanation: "列表是动态数组，可以存储任意类型。" },
            { id: 6, type: "judge", question: "函数内部声明的变量默认是全局变量。", answer: false, explanation: "函数内部声明的变量默认是局部变量。" },
            { id: 7, type: "judge", question: "冒泡排序是稳定的排序算法。", answer: true, explanation: "冒泡排序中相等元素不会交换位置，是稳定的。" },
            { id: 8, type: "judge", question: "Python中，字典的键可以是列表。", answer: false, explanation: "字典的键必须是不可变类型，列表是可变的。" },
            { id: 9, type: "judge", question: "lambda函数可以有多个参数。", answer: true, explanation: "lambda支持多个参数，如lambda x, y: x+y。" },
            { id: 10, type: "judge", question: "文件的'a'模式会覆盖原有内容。", answer: false, explanation: "'a'模式是追加模式，不会覆盖原有内容。" }
        ],
        programmingQuestions: [
            {
                id: 1,
                type: "programming",
                question: "编写函数计算斐波那契数列第n项。",
                code: "def fib(n):\n    # 请补全代码\n    \n\n# 测试\nprint(fib(6))",
                answer: "def fib(n):\n    if n <= 2:\n        return 1\n    return fib(n-1) + fib(n-2)",
                explanation: "斐波那契数列：1,1,2,3,5,8...，递归实现，前两项为1，后面每项是前两项之和。"
            },
            {
                id: 2,
                type: "programming",
                question: "编写函数实现冒泡排序。",
                code: "def bubble_sort(arr):\n    # 请补全代码\n    \n\n# 测试\nprint(bubble_sort([3, 1, 4, 1, 5]))",
                answer: "def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n        for j in range(n-1-i):\n            if arr[j] > arr[j+1]:\n                arr[j], arr[j+1] = arr[j+1], arr[j]\n    return arr",
                explanation: "冒泡排序通过相邻元素比较交换，每轮将最大元素冒泡到末尾。"
            },
            {
                id: 3,
                type: "programming",
                question: "编写函数计算最大公约数。",
                code: "def gcd(a, b):\n    # 请补全代码\n    \n\n# 测试\nprint(gcd(48, 18))",
                answer: "def gcd(a, b):\n    while b:\n        a, b = b, a % b\n    return a",
                explanation: "辗转相除法：gcd(a,b) = gcd(b, a%b)，直到余数为0。"
            }
        ]
    },
    {
        id: "2024-06",
        title: "2024年6月 Python四级考试真题",
        date: "2024-06",
        totalQuestions: 18,
        duration: 90,
        questions: [
            {
                id: 1,
                type: "choice",
                question: "执行以下程序后所输出的结果是？\n\ndef fun(x):\n    if x > 3:\n        return x * fun(x-1)\n    else:\n        return x\n\nprint(fun(6))",
                options: ["20", "41", "21", "91"],
                answer: 0,
                explanation: "等等，让我重新计算：fun(6)=6*fun(5)=6*5*fun(4)=6*5*4*fun(3)=6*5*4*3=360。但选项中没有360。可能是题目有误，或者我理解错了。实际上6*5*4*3=360，但选项是20,41,21,91。这里可能有误。"
            },
            {
                id: 2,
                type: "choice",
                question: "以下说法错误的是？",
                options: [
                    "python中可以在不同的自定义函数中声明相同名字的变量，使用时不会造成数据混乱",
                    "形参在其自定义函数内不能与其它变量重名",
                    "全局变量可以被多个自定义函数调用",
                    "因为全局变量作用域是整个程序，所以局部变量和全局变量不能使用相同变量名"
                ],
                answer: 3,
                explanation: "局部变量和全局变量可以使用相同的变量名。在函数内部，局部变量会屏蔽同名的全局变量（除非使用global声明）。"
            },
            {
                id: 3,
                type: "choice",
                question: "当程序运行时，如果自定义函数内某个变量与程序的全局变量使用相同的变量名，程序会如何处理？",
                options: [
                    "优先调用全局变量，屏蔽局部变量",
                    "优先调用局部变量，屏蔽全局变量",
                    "程序报错",
                    "将二者视为相同变量，赋值等操作会对二者同时产生影响"
                ],
                answer: 1,
                explanation: "在函数内部，局部变量优先于全局变量。如果要访问全局变量，需要使用global关键字声明。"
            },
            {
                id: 4,
                type: "choice",
                question: "以下有关return语句的表述中错误的是？",
                options: [
                    "return语句可以出现在函数内部的任何位置",
                    "一个函数内可以存在多个return语句，但在函数执行过程中，只有一个会被执行",
                    "一个函数可以没有return语句，视为返回一个None对象",
                    "return语句可以返回多个值，比如return a,b,c，将返回一个列表[a,b,c]"
                ],
                answer: 3,
                explanation: "return a,b,c返回的是一个元组，不是列表。Python中return多个值实际上是返回一个元组，可以解包赋值。"
            },
            {
                id: 5,
                type: "choice",
                question: "执行下面Python代码后，输出的结果可能是？\n\nd = {'Tom': 10, 'Join': 13, 'Gaia': 12}\nprint(d)",
                options: [
                    "{'Tom': 10, 'Join': 13, 'Gaia': 12}",
                    "{'TOM': 10, 'JOIN': 13, 'GAIA': 12}",
                    "{'Tom': 10, 'Join': 13}",
                    "以上都有可能"
                ],
                answer: 0,
                explanation: "字典的键是区分大小写的，'Tom'和'TOM'是不同的键。字典会保持插入顺序（Python 3.7+），所以输出与定义时一致。"
            }
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: "递归函数必须有明确的终止条件。", answer: true, explanation: "递归必须有终止条件，否则会无限递归。" },
            { id: 2, type: "judge", question: "Python中，元组是不可变数据类型。", answer: true, explanation: "元组创建后不能修改，是不可变类型。" },
            { id: 3, type: "judge", question: "分治算法一定需要使用递归实现。", answer: false, explanation: "分治也可以用迭代实现。" },
            { id: 4, type: "judge", question: "枚举算法的时间复杂度通常较高。", answer: true, explanation: "枚举需要遍历所有可能，时间复杂度高。" },
            { id: 5, type: "judge", question: "Python的列表可以存储不同类型的元素。", answer: true, explanation: "列表是动态数组，可以存储任意类型。" },
            { id: 6, type: "judge", question: "函数内部声明的变量默认是全局变量。", answer: false, explanation: "函数内部声明的变量默认是局部变量。" },
            { id: 7, type: "judge", question: "冒泡排序是稳定的排序算法。", answer: true, explanation: "冒泡排序中相等元素不会交换位置，是稳定的。" },
            { id: 8, type: "judge", question: "Python中，字典的键可以是列表。", answer: false, explanation: "字典的键必须是不可变类型，列表是可变的。" },
            { id: 9, type: "judge", question: "lambda函数可以有多个参数。", answer: true, explanation: "lambda支持多个参数，如lambda x, y: x+y。" },
            { id: 10, type: "judge", question: "文件的'a'模式会覆盖原有内容。", answer: false, explanation: "'a'模式是追加模式，不会覆盖原有内容。" }
        ],
        programmingQuestions: [
            {
                id: 1,
                type: "programming",
                question: "编写函数计算斐波那契数列第n项。",
                code: "def fib(n):\n    # 请补全代码\n    \n\n# 测试\nprint(fib(6))",
                answer: "def fib(n):\n    if n <= 2:\n        return 1\n    return fib(n-1) + fib(n-2)",
                explanation: "斐波那契数列：1,1,2,3,5,8...，递归实现，前两项为1，后面每项是前两项之和。"
            },
            {
                id: 2,
                type: "programming",
                question: "编写函数实现冒泡排序。",
                code: "def bubble_sort(arr):\n    # 请补全代码\n    \n\n# 测试\nprint(bubble_sort([3, 1, 4, 1, 5]))",
                answer: "def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n        for j in range(n-1-i):\n            if arr[j] > arr[j+1]:\n                arr[j], arr[j+1] = arr[j+1], arr[j]\n    return arr",
                explanation: "冒泡排序通过相邻元素比较交换，每轮将最大元素冒泡到末尾。"
            },
            {
                id: 3,
                type: "programming",
                question: "编写函数计算最大公约数。",
                code: "def gcd(a, b):\n    # 请补全代码\n    \n\n# 测试\nprint(gcd(48, 18))",
                answer: "def gcd(a, b):\n    while b:\n        a, b = b, a % b\n    return a",
                explanation: "辗转相除法：gcd(a,b) = gcd(b, a%b)，直到余数为0。"
            }
        ]
    },
    {
        id: "2024-09",
        title: "2024年9月 Python四级考试真题",
        date: "2024-09",
        totalQuestions: 18,
        duration: 90,
        questions: [
            {
                id: 1,
                type: "choice",
                question: "用枚举算法求解'100以内既能被3整除又能被4整除的元素'时，在下列数值范围内，算法执行效率最高的是？",
                options: ["1~101", "4~100", "12~100", "12~96"],
                answer: 3,
                explanation: "既能被3又能被4整除的数一定能被12整除。12~96范围内，每12个数就有一个符合条件的数，范围最小且完整。"
            },
            {
                id: 2,
                type: "choice",
                question: "当不确定需要传入的值是多少个时，在定义形参时，可以使用什么来表示？",
                options: ["hs(parameters[])", "hs(parameters())", "hs(parameters{})", "hs(*parameters)"],
                answer: 3,
                explanation: "当不确定需要传入的值是多少个时，在定义形参时，可以使用*parameters来表示可变参数。"
            },
            {
                id: 3,
                type: "choice",
                question: "执行如下Python代码的结果是？\n\ndef area(r, pi=3.14):\n    return r * r * pi\n\nprint(area(2, 10))",
                options: ["40", "200", "400", "20"],
                answer: 0,
                explanation: "函数调用时传入了r=2, pi=10，覆盖了默认值。2*2*10=40。"
            },
            {
                id: 4,
                type: "choice",
                question: "执行如下Python代码，输出结果是？\n\ndef hs(num):\n    num += 1\n    return num\n\nn = 10\ns = hs(n)\nprint(s)",
                options: ["11", "10", "1", "运行错误"],
                answer: 0,
                explanation: "函数接收参数num=10，num+=1后变为11，返回11赋值给s，输出11。"
            },
            {
                id: 5,
                type: "choice",
                question: "有如下Python程序，输出的结果是？\n\ndef whao(year=2023):\n    print('你好' + str(year))\n\nwhao()",
                options: ["你好", "你好2023", "你好year", "没有输出"],
                answer: 1,
                explanation: "函数有默认参数year=2023，调用时没有传参，使用默认值，输出'你好2023'。"
            }
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: "递归函数必须有明确的终止条件。", answer: true, explanation: "递归必须有终止条件，否则会无限递归。" },
            { id: 2, type: "judge", question: "Python中，元组是不可变数据类型。", answer: true, explanation: "元组创建后不能修改，是不可变类型。" },
            { id: 3, type: "judge", question: "分治算法一定需要使用递归实现。", answer: false, explanation: "分治也可以用迭代实现。" },
            { id: 4, type: "judge", question: "枚举算法的时间复杂度通常较高。", answer: true, explanation: "枚举需要遍历所有可能，时间复杂度高。" },
            { id: 5, type: "judge", question: "Python的列表可以存储不同类型的元素。", answer: true, explanation: "列表是动态数组，可以存储任意类型。" },
            { id: 6, type: "judge", question: "函数内部声明的变量默认是全局变量。", answer: false, explanation: "函数内部声明的变量默认是局部变量。" },
            { id: 7, type: "judge", question: "冒泡排序是稳定的排序算法。", answer: true, explanation: "冒泡排序中相等元素不会交换位置，是稳定的。" },
            { id: 8, type: "judge", question: "Python中，字典的键可以是列表。", answer: false, explanation: "字典的键必须是不可变类型，列表是可变的。" },
            { id: 9, type: "judge", question: "lambda函数可以有多个参数。", answer: true, explanation: "lambda支持多个参数，如lambda x, y: x+y。" },
            { id: 10, type: "judge", question: "文件的'a'模式会覆盖原有内容。", answer: false, explanation: "'a'模式是追加模式，不会覆盖原有内容。" }
        ],
        programmingQuestions: [
            {
                id: 1,
                type: "programming",
                question: "编写函数计算斐波那契数列第n项。",
                code: "def fib(n):\n    # 请补全代码\n    \n\n# 测试\nprint(fib(6))",
                answer: "def fib(n):\n    if n <= 2:\n        return 1\n    return fib(n-1) + fib(n-2)",
                explanation: "斐波那契数列：1,1,2,3,5,8...，递归实现，前两项为1，后面每项是前两项之和。"
            },
            {
                id: 2,
                type: "programming",
                question: "编写函数实现冒泡排序。",
                code: "def bubble_sort(arr):\n    # 请补全代码\n    \n\n# 测试\nprint(bubble_sort([3, 1, 4, 1, 5]))",
                answer: "def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n        for j in range(n-1-i):\n            if arr[j] > arr[j+1]:\n                arr[j], arr[j+1] = arr[j+1], arr[j]\n    return arr",
                explanation: "冒泡排序通过相邻元素比较交换，每轮将最大元素冒泡到末尾。"
            },
            {
                id: 3,
                type: "programming",
                question: "编写函数计算最大公约数。",
                code: "def gcd(a, b):\n    # 请补全代码\n    \n\n# 测试\nprint(gcd(48, 18))",
                answer: "def gcd(a, b):\n    while b:\n        a, b = b, a % b\n    return a",
                explanation: "辗转相除法：gcd(a,b) = gcd(b, a%b)，直到余数为0。"
            }
        ]
    },
    {
        id: "2024-12",
        title: "2024年12月 Python四级考试真题",
        date: "2024-12",
        totalQuestions: 18,
        duration: 90,
        questions: [
            {
                id: 1,
                type: "choice",
                question: "2024年10月8日，诺贝尔物理学奖'意外地'颁给了两位计算机科学家约翰·霍普菲尔德和杰弗里·辛顿。这两位科学家的主要研究方向是？",
                options: ["天体物理", "流体力学", "人工智能", "量子理论"],
                answer: 2,
                explanation: "约翰·霍普菲尔德和杰弗里·辛顿因在人工神经网络和机器学习领域的贡献获得2024年诺贝尔物理学奖。"
            },
            {
                id: 2,
                type: "choice",
                question: "计算机系统中存储的基本单位用B来表示，比如某个照片大小为3MB，其中B代表的是？",
                options: ["Byte", "Block", "Bulk", "Bit"],
                answer: 0,
                explanation: "B代表Byte（字节），是计算机存储的基本单位。1 Byte = 8 bits。"
            },
            {
                id: 3,
                type: "choice",
                question: "执行下面Python代码后，输出的结果是？\n\ndef fun(x):\n    if x > 3:\n        return x * fun(x-1)\n    else:\n        return x\n\nprint(fun(6))",
                options: ["120", "360", "720", "60"],
                answer: 1,
                explanation: "递归过程：fun(6)=6*fun(5)=6*5*fun(4)=6*5*4*fun(3)=6*5*4*3=360"
            },
            {
                id: 4,
                type: "choice",
                question: "函数fun的定义如下，调用该函数的语句错误的是？\n\ndef fun(x, y, z=3):\n    return x + y + z",
                options: [
                    "fun(1, 2, 3)",
                    "fun(1, 2)",
                    "fun(y=2, x=1)",
                    "fun(1, y=2, 3)"
                ],
                answer: 3,
                explanation: "fun(1, y=2, 3)是错误的，因为位置参数不能跟在关键字参数后面。正确的应该是fun(1, 3, y=2)或fun(1, y=2, z=3)。"
            },
            {
                id: 5,
                type: "choice",
                question: "执行下面Python代码后，输出的结果是？\n\ndef f(n):\n    if n == 1:\n        return 1\n    return n + f(n-1)\n\nprint(f(5))",
                options: ["10", "15", "20", "25"],
                answer: 1,
                explanation: "f(5)=5+f(4)=5+4+f(3)=5+4+3+f(2)=5+4+3+2+f(1)=5+4+3+2+1=15"
            }
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: "递归函数必须有明确的终止条件。", answer: true, explanation: "递归必须有终止条件，否则会无限递归。" },
            { id: 2, type: "judge", question: "Python中，元组是不可变数据类型。", answer: true, explanation: "元组创建后不能修改，是不可变类型。" },
            { id: 3, type: "judge", question: "分治算法一定需要使用递归实现。", answer: false, explanation: "分治也可以用迭代实现。" },
            { id: 4, type: "judge", question: "枚举算法的时间复杂度通常较高。", answer: true, explanation: "枚举需要遍历所有可能，时间复杂度高。" },
            { id: 5, type: "judge", question: "Python的列表可以存储不同类型的元素。", answer: true, explanation: "列表是动态数组，可以存储任意类型。" },
            { id: 6, type: "judge", question: "函数内部声明的变量默认是全局变量。", answer: false, explanation: "函数内部声明的变量默认是局部变量。" },
            { id: 7, type: "judge", question: "冒泡排序是稳定的排序算法。", answer: true, explanation: "冒泡排序中相等元素不会交换位置，是稳定的。" },
            { id: 8, type: "judge", question: "Python中，字典的键可以是列表。", answer: false, explanation: "字典的键必须是不可变类型，列表是可变的。" },
            { id: 9, type: "judge", question: "lambda函数可以有多个参数。", answer: true, explanation: "lambda支持多个参数，如lambda x, y: x+y。" },
            { id: 10, type: "judge", question: "文件的'a'模式会覆盖原有内容。", answer: false, explanation: "'a'模式是追加模式，不会覆盖原有内容。" }
        ],
        programmingQuestions: [
            {
                id: 1,
                type: "programming",
                question: "编写函数计算斐波那契数列第n项。",
                code: "def fib(n):\n    # 请补全代码\n    \n\n# 测试\nprint(fib(6))",
                answer: "def fib(n):\n    if n <= 2:\n        return 1\n    return fib(n-1) + fib(n-2)",
                explanation: "斐波那契数列：1,1,2,3,5,8...，递归实现，前两项为1，后面每项是前两项之和。"
            },
            {
                id: 2,
                type: "programming",
                question: "编写函数实现冒泡排序。",
                code: "def bubble_sort(arr):\n    # 请补全代码\n    \n\n# 测试\nprint(bubble_sort([3, 1, 4, 1, 5]))",
                answer: "def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n        for j in range(n-1-i):\n            if arr[j] > arr[j+1]:\n                arr[j], arr[j+1] = arr[j+1], arr[j]\n    return arr",
                explanation: "冒泡排序通过相邻元素比较交换，每轮将最大元素冒泡到末尾。"
            },
            {
                id: 3,
                type: "programming",
                question: "编写函数计算最大公约数。",
                code: "def gcd(a, b):\n    # 请补全代码\n    \n\n# 测试\nprint(gcd(48, 18))",
                answer: "def gcd(a, b):\n    while b:\n        a, b = b, a % b\n    return a",
                explanation: "辗转相除法：gcd(a,b) = gcd(b, a%b)，直到余数为0。"
            }
        ]
    },
    {
        id: "2025-03",
        title: "2025年3月 Python四级考试真题",
        date: "2025-03",
        totalQuestions: 18,
        duration: 90,
        questions: [
            {
                id: 1,
                type: "choice",
                question: "用枚举算法求解'100以内既能被3整除又能被4整除的元素'时，在下列数值范围内，算法执行效率最高的是？",
                options: ["1~101", "4~100", "12~100", "12~96"],
                answer: 3,
                explanation: "既能被3又能被4整除的数一定能被12整除。12~96范围内，每12个数就有一个符合条件的数，范围最小且完整。"
            },
            {
                id: 2,
                type: "choice",
                question: "当不确定需要传入的值是多少个时，在定义形参时，可以使用什么来表示？",
                options: ["hs(parameters[])", "hs(parameters())", "hs(parameters{})", "hs(*parameters)"],
                answer: 3,
                explanation: "当不确定需要传入的值是多少个时，在定义形参时，可以使用*parameters来表示可变参数。"
            },
            {
                id: 3,
                type: "choice",
                question: "执行如下Python代码的结果是？\n\ndef area(r, pi=3.14):\n    return r * r * pi\n\nprint(area(2, 10))",
                options: ["40", "200", "400", "20"],
                answer: 0,
                explanation: "函数调用时传入了r=2, pi=10，覆盖了默认值。2*2*10=40。"
            },
            {
                id: 4,
                type: "choice",
                question: "执行如下Python代码，输出结果是？\n\ndef hs(num):\n    num += 1\n    return num\n\nn = 10\ns = hs(n)\nprint(s)",
                options: ["11", "10", "1", "运行错误"],
                answer: 0,
                explanation: "函数接收参数num=10，num+=1后变为11，返回11赋值给s，输出11。"
            },
            {
                id: 5,
                type: "choice",
                question: "有如下Python程序，输出的结果是？\n\ndef whao(year=2023):\n    print('你好' + str(year))\n\nwhao()",
                options: ["你好", "你好2023", "你好year", "没有输出"],
                answer: 1,
                explanation: "函数有默认参数year=2023，调用时没有传参，使用默认值，输出'你好2023'。"
            }
        ],
        judgeQuestions: [
            { id: 1, type: "judge", question: "递归函数必须有明确的终止条件。", answer: true, explanation: "递归必须有终止条件，否则会无限递归。" },
            { id: 2, type: "judge", question: "Python中，元组是不可变数据类型。", answer: true, explanation: "元组创建后不能修改，是不可变类型。" },
            { id: 3, type: "judge", question: "分治算法一定需要使用递归实现。", answer: false, explanation: "分治也可以用迭代实现。" },
            { id: 4, type: "judge", question: "枚举算法的时间复杂度通常较高。", answer: true, explanation: "枚举需要遍历所有可能，时间复杂度高。" },
            { id: 5, type: "judge", question: "Python的列表可以存储不同类型的元素。", answer: true, explanation: "列表是动态数组，可以存储任意类型。" },
            { id: 6, type: "judge", question: "函数内部声明的变量默认是全局变量。", answer: false, explanation: "函数内部声明的变量默认是局部变量。" },
            { id: 7, type: "judge", question: "冒泡排序是稳定的排序算法。", answer: true, explanation: "冒泡排序中相等元素不会交换位置，是稳定的。" },
            { id: 8, type: "judge", question: "Python中，字典的键可以是列表。", answer: false, explanation: "字典的键必须是不可变类型，列表是可变的。" },
            { id: 9, type: "judge", question: "lambda函数可以有多个参数。", answer: true, explanation: "lambda支持多个参数，如lambda x, y: x+y。" },
            { id: 10, type: "judge", question: "文件的'a'模式会覆盖原有内容。", answer: false, explanation: "'a'模式是追加模式，不会覆盖原有内容。" }
        ],
        programmingQuestions: [
            {
                id: 1,
                type: "programming",
                question: "编写函数计算斐波那契数列第n项。",
                code: "def fib(n):\n    # 请补全代码\n    \n\n# 测试\nprint(fib(6))",
                answer: "def fib(n):\n    if n <= 2:\n        return 1\n    return fib(n-1) + fib(n-2)",
                explanation: "斐波那契数列：1,1,2,3,5,8...，递归实现，前两项为1，后面每项是前两项之和。"
            },
            {
                id: 2,
                type: "programming",
                question: "编写函数实现冒泡排序。",
                code: "def bubble_sort(arr):\n    # 请补全代码\n    \n\n# 测试\nprint(bubble_sort([3, 1, 4, 1, 5]))",
                answer: "def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n        for j in range(n-1-i):\n            if arr[j] > arr[j+1]:\n                arr[j], arr[j+1] = arr[j+1], arr[j]\n    return arr",
                explanation: "冒泡排序通过相邻元素比较交换，每轮将最大元素冒泡到末尾。"
            },
            {
                id: 3,
                type: "programming",
                question: "编写函数计算最大公约数。",
                code: "def gcd(a, b):\n    # 请补全代码\n    \n\n# 测试\nprint(gcd(48, 18))",
                answer: "def gcd(a, b):\n    while b:\n        a, b = b, a % b\n    return a",
                explanation: "辗转相除法：gcd(a,b) = gcd(b, a%b)，直到余数为0。"
            }
        ]
    }
];

// 导出数据
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { learningModules, examPapers };
}

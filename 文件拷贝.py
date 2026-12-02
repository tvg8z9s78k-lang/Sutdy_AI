# f_src_path = "C:/Users/12111/Pictures/abc.jpg"

# f_dst_path = "D:/a/abc_new2.jpg"

# # f_src = open(f_src_path, "rb")

# # data = f_src.read()

# # f_dst = open(f_dst_path, "wb")

# # f_dst.write(data)

# # f_src.close()
# # f_dst.close()
# # print("拷贝完成")

# with open(f_src_path, "rb") as f_src:
#     with open(f_dst_path, "wb") as f_dst:
#         for data in f_src:
#             f_dst.write(data)

# print("拷贝完成")

import os
dir_path = "D:/a"
def print_dir_all_content(dir_path):
    content_list = os.listdir(dir_path)
    for ele in content_list:
        dir_ele = dir_path + "/" + ele
        if os.path.isdir(dir_ele):
            print(f"目录: {dir_ele}")
            print_dir_all_content(dir_ele)
        else:
            print(f"文件: {dir_ele}")

print_dir_all_content(dir_path)
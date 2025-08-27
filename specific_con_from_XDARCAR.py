from pymatgen.io.vasp.outputs import Xdatcar
from pymatgen.io.vasp.inputs import Poscar

# choose a contcar to generate
N = 20

def extract_structure_at_step(xdatcar_file, step_index, output_filename):
    # 读取XDATCAR文件
    xdatcar = Xdatcar(xdatcar_file)

    # 获取指定步骤的结构
    try:
        selected_structure = xdatcar.structures[step_index - 1]
    except IndexError:
        print(f"Error: Step index {step_index} is out of range.")
        return

    # 保存选定的结构为CONTCAR文件
    poscar = Poscar(selected_structure)
    poscar.write_file(output_filename)
    print(f"Saved structure at step {step_index} as {output_filename}")

# 用法示例
xdatcar_file_path = "XDATCAR"  # 请替换为你的XDATCAR文件的实际路径
step_to_extract = N  # 请替换为你想提取的步骤索引
output_filename = f"CONTCAR_step_{step_to_extract:03d}"

extract_structure_at_step(xdatcar_file_path, step_to_extract, output_filename)

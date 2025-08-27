#!/bin/bash 

# rm -r data
# foldername=data
# mkdir ../$foldername

# mv 0-energy.dat ../$foldername   # 文件夹名字
# mv ../$foldername . 

for i in $(ls -l  ./ | awk '/^d/ {print $NF}'); 
do 
    cp average_force.py $i
    cd $i/
    T1=`grep "E0" OSZICAR | awk '{printf "%.3f\n", $5}'`   # 提取体系基态能量	
    python average_force.py > force_ave.dat    # 计算原子平均受力
    T2=`grep "Average Forces " force_ave.dat | awk '{printf "%.3f\n", $5}'`    # 提取原子平均受力情况
    T3=`grep "external pressure" OUTCAR | awk '{printf "%.3f\n", $4}'`   # 提取体系 stress tensor； 单位kB
    cd ../
    echo $i E0= $T1 F_ave_per_atom= $T2 External_pressure_in_kB $T3 >> result.dat 
done     




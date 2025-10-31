player_position = (10, 20)

cursor_position = (50, )

empty_tuple = ()
player_position_3d = (10,20,15)
#index (indices) 0 1 2

print(f"player_position is at {player_position_3d}")
print(F"cursor_position is at {cursor_position}"
      F"empty_tuple is at {empty_tuple}"
      F"player_position is at {player_position_3d}")
print(f"3d player position is at {player_position_3d}"
      f"3d Player x position is at {player_position_3d[0]}")
for index in range(3):
    print(f"index #{index}: {player_position_3d[index]}")
new_player_position_3d = (player_position_3d[0] + 5, player_position_3d[1] + 5, player_position_3d[2] + 5)
print(f" new player position is at {new_player_position_3d})

player_position_3d = (player_position_3d[0] + 5, player_position_3d[1] + 5, player_position_3d[2])
print(f" new player position is at {new_player_position_3d})")
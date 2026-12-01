package org.mtr.mapping.mapper;


import net.minecraft.network.protocol.game.ClientGamePacketListener;
import net.minecraft.network.protocol.Packet;
import net.minecraft.network.protocol.game.ClientboundBlockEntityDataPacket;
import org.mtr.mapping.annotation.MappedMethod;
import org.mtr.mapping.holder.*;

public abstract class BlockEntityExtension extends BlockEntityAbstractMapping {

	@MappedMethod
	public BlockEntityExtension(BlockEntityType<?> type, BlockPos blockPos, BlockState blockState) {
		super(type, blockPos, blockState);
	}

	@Deprecated
	@Override
	protected final void writeNbt(net.minecraft.nbt.CompoundTag nbt) {
		super.writeNbt(nbt);
		writeCompoundTag(new CompoundTag(nbt));
	}

	@Deprecated
	@Override
	public final void readNbt(net.minecraft.nbt.CompoundTag nbt) {
		super.readNbt(nbt);
		readCompoundTag(new CompoundTag(nbt));
	}

	@MappedMethod
	public void writeCompoundTag(CompoundTag compoundTag) {
	}

	@MappedMethod
	public void readCompoundTag(CompoundTag compoundTag) {
	}

	@Deprecated
	@Override
	public final Packet<ClientGamePacketListener> toUpdatePacket() {
		return ClientboundBlockEntityDataPacket.create(this);
	}

	@Deprecated
	@Override
	public final net.minecraft.nbt.CompoundTag toInitialChunkDataNbt() {
		return createNbt();
	}

	@MappedMethod
	public void blockEntityTick() {
	}

	@MappedMethod
	@Override
	public void markDirty2() {
		super.markDirty2();
		final net.minecraft.world.level.block.state.BlockState blockState = getCachedState();
		if (world != null && !world.isClient && blockState != null) {
			world.updateListeners(pos, blockState, blockState, net.minecraft.world.level.block.Block.NOTIFY_LISTENERS);
		}
	}

	@MappedMethod
	public double getRenderDistance2() {
		return 0;
	}
}

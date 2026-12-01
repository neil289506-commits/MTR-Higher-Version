package org.mtr.mapping.registry;

import net.minecraft.network.FriendlyByteBuf;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;

/**
 * 26.x 的網路改為 payload 式，這裡用單一 payload 包住 mapping 自己的位元組資料
 */
public record PacketPayload(byte[] data) implements CustomPacketPayload {

	/**
	 * 在 {@link Registry#setupPackets} 時依傳入的 Identifier 建立
	 */
	public static CustomPacketPayload.Type<PacketPayload> type;
	public static final StreamCodec<FriendlyByteBuf, PacketPayload> CODEC = StreamCodec.of((buf, payload) -> buf.writeByteArray(payload.data), buf -> new PacketPayload(buf.readByteArray()));

	@Override
	public Type<? extends CustomPacketPayload> type() {
		return type;
	}
}
